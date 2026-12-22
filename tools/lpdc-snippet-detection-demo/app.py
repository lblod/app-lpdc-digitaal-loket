"""
Test app for the span extraction: pick a municipality and one of its decisions or uploaded source documents, see the
text the service processes (the decision's prov:value, the document's lpdc:extractedHtml), start a task, and see the
candidate LPDC fields highlighted. The highlights are read from the annotations the service wrote to the triplestore.
"""
import html
import math
import os
import time

import requests
import streamlit as st
import streamlit.components.v1 as components

# Through mu-auth (sparql-parser), with sudo: it stores long literals (e.g. a source document's extracted HTML) in
# Virtuoso as abbreviation IRIs, and only expands them for queries through it
SPARQL_ENDPOINT = os.environ.get("SPARQL_ENDPOINT", "http://database:8890/sparql")
SUDO = {"mu-auth-sudo": "true"}
SERVICE_URL = os.environ.get("SERVICE_URL", "http://lpdc-snippet-detection-service")
AI_GRAPH = os.environ.get("AI_GRAPH", "http://mu.semte.ch/graphs/lpdc-snippet-detection-test")
JOB_GRAPH = os.environ.get("JOB_GRAPH", "http://mu.semte.ch/graphs/jobs")

STATUS = "http://redpencil.data.gift/id/concept/JobStatus/"
PREFIXES = {
    "https://productencatalogus.data.vlaanderen.be/ns/ipdc-lpdc#": "lpdcExt:",
    "http://purl.org/dc/terms/": "dct:",
    "http://data.europa.eu/m8g/": "m8g:",
    "http://purl.org/vocab/cpsv#": "cpsv:",
    "http://vocab.belgif.be/ns/publicservice#": "ps:",
    "http://schema.org/": "schema:",
    "http://www.w3.org/2000/01/rdf-schema#": "rdfs:",
    "http://www.w3.org/ns/dcat#": "dcat:",
    "http://purl.org/pav/": "pav:",
    "http://www.w3.org/ns/prov#": "prov:",
    "http://data.lblod.info/vocabularies/lpdc/": "lpdc:",
}
# The field a span is a candidate for, by its predicate: the instance's own properties, and the relations to its nested
# items (whose span counts as their description). Labels as in frontend-lpdc where it has them, otherwise ours
L, D, M, C, S = ("https://productencatalogus.data.vlaanderen.be/ns/ipdc-lpdc#", "http://purl.org/dc/terms/",
                 "http://data.europa.eu/m8g/", "http://purl.org/vocab/cpsv#", "http://schema.org/")
FIELDS = {
    D + "title": "Titel",
    D + "description": "Beschrijving",
    L + "additionalDescription": "Aanvullende beschrijving",
    L + "exception": "Uitzonderingen",
    L + "regulation": "Regelgeving",
    "http://vocab.belgif.be/ns/publicservice#hasRequirement": "Voorwaarde",
    M + "hasSupportingEvidence": "Bewijsstuk (bij voorwaarde)",
    C + "follows": "Procedure",
    L + "hasWebsite": "Website (bij procedure)",
    M + "hasCost": "Kosten",
    C + "produces": "Financieel voordeel",
    M + "hasLegalResource": "Regelgevende bron",
    M + "hasContactPoint": "Contactgegevens",
    L + "address": "Adres (bij contactgegevens)",
    "http://www.w3.org/2000/01/rdf-schema#seeAlso": "Meer info (website)",
    L + "targetAudience": "Doelgroepen",
    M + "thematicArea": "Thema's",
    D + "type": "Producttype",
    D + "spatial": "Geografisch toepassingsgebied",
    M + "hasCompetentAuthority": "Bevoegde overheid",
    L + "competentAuthorityLevel": "Bevoegd bestuursniveau",
    L + "hasExecutingAuthority": "Uitvoerende overheid",
    L + "executingAuthorityLevel": "Uitvoerend bestuursniveau",
    S + "startDate": "Startdatum",
    S + "endDate": "Einddatum",
    S + "availabilityStarts": "Beschikbaar vanaf",
    S + "availabilityEnds": "Beschikbaar tot",
    "http://www.w3.org/ns/dcat#keyword": "Trefwoorden",
    D + "language": "Taal",
    L + "publicationMedium": "Publicatiekanaal",
    L + "yourEuropeCategory": "Your Europe-categorie",
    L + "instanceTag": "Tags",
    D + "source": "Concept",
    "http://purl.org/pav/createdBy": "Aangemaakt door",
    S + "dateCreated": "Aanmaakdatum",
    S + "dateModified": "Wijzigingsdatum",
    L + "isArchived": "Gearchiveerd",
}


def sparql(query: str) -> list[dict]:
    response = requests.post(SPARQL_ENDPOINT, data={"query": query},
                             headers={"Accept": "application/sparql-results+json", **SUDO}, timeout=120)
    response.raise_for_status()
    return [{key: value["value"] for key, value in row.items()} for row in response.json()["results"]["bindings"]]


def sparql_update(update: str) -> None:
    requests.post(SPARQL_ENDPOINT, data={"update": update}, headers=SUDO, timeout=120).raise_for_status()


# A decision's municipality: the administrative unit governed by the body that passed it. eli:passed_by refers to the
# body in a given period, a time specialisation of the body itself; or to the body itself
UNIT_OF_DECISION = """
    ?decision eli:passed_by ?bodyInTime .
    OPTIONAL { ?bodyInTime mandaat:isTijdspecialisatieVan|generiek:isTijdspecialisatieVan ?timeless }
    BIND(COALESCE(?timeless, ?bodyInTime) AS ?body)
    ?body besluit:bestuurt ?unit .
"""
UNIT_PREFIXES = """
    PREFIX besluit: <http://data.vlaanderen.be/ns/besluit#>
    PREFIX eli: <http://data.europa.eu/eli/ontology#>
    PREFIX mandaat: <http://data.vlaanderen.be/ns/mandaat#>
    PREFIX generiek: <https://data.vlaanderen.be/ns/generiek#>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    PREFIX prov: <http://www.w3.org/ns/prov#>
    PREFIX mu: <http://mu.semte.ch/vocabularies/core/>
    PREFIX lpdc: <http://data.lblod.info/vocabularies/lpdc/>
    PREFIX dct: <http://purl.org/dc/terms/>
"""
# An uploaded source document's municipality: the one whose organisation graph holds it,
# http://mu.semte.ch/graphs/organizations/<uuid of the administrative unit>/LoketLB-LPDCGebruiker
UNIT_OF_DOCUMENT = """
    GRAPH ?graph { ?document a lpdc:SourceDocument }
    ?unit a besluit:Bestuurseenheid ; mu:uuid ?id .
    FILTER(STRSTARTS(STR(?graph), CONCAT("http://mu.semte.ch/graphs/organizations/", STR(?id), "/")))
"""
TEXT_OF_DECISION = "http://www.w3.org/ns/prov#value"
TEXT_OF_DOCUMENT = "http://data.lblod.info/vocabularies/lpdc/extractedHtml"


@st.cache_data(ttl=600)
def municipalities() -> list[dict]:
    """
    The administrative units that passed decisions or uploaded source documents, with their name. Decisions can be in
    any graph.
    """
    return sparql(f"""
        {UNIT_PREFIXES}
        SELECT ?unit (SAMPLE(?name) AS ?label) WHERE {{
          {{ SELECT DISTINCT ?unit WHERE {{
               {{ ?decision a besluit:Besluit . {UNIT_OF_DECISION} }} UNION {{ {UNIT_OF_DOCUMENT} }}
          }} }}
          OPTIONAL {{ ?unit skos:prefLabel ?name }}
        }} GROUP BY ?unit ORDER BY ?label
    """)


@st.cache_data(ttl=600)
def decisions(unit: str) -> list[dict]:
    """
    The municipality's decisions with exactly one prov:value: the service processes that one literal. A decision with
    more than one (e.g. one per article) is left out, as it is not clear which literal the offsets would refer to.
    """
    return sparql(f"""
        {UNIT_PREFIXES}
        SELECT ?decision (SAMPLE(?t) AS ?title) WHERE {{
          {{ SELECT ?decision WHERE {{
               ?decision a besluit:Besluit ; prov:value ?value .
               {UNIT_OF_DECISION.replace("?unit", f"<{unit}>")}
             }} GROUP BY ?decision HAVING (COUNT(DISTINCT ?value) = 1) }}
          OPTIONAL {{ ?decision eli:title ?t }}
        }} GROUP BY ?decision ORDER BY ?title
    """)


@st.cache_data(ttl=60)
def source_documents(unit: str) -> list[dict]:
    """
    The source documents the municipality uploaded, with exactly one lpdc:extractedHtml (made by
    lpdc-document-to-html-service): the service processes that one literal. One without it is not converted yet.
    """
    return sparql(f"""
        {UNIT_PREFIXES}
        SELECT ?document (SAMPLE(?t) AS ?title) (SAMPLE(?m) AS ?modified) WHERE {{
          {{ SELECT ?document WHERE {{
               {UNIT_OF_DOCUMENT.replace("?unit", f"<{unit}>")}
               ?document lpdc:extractedHtml ?html .
             }} GROUP BY ?document HAVING (COUNT(DISTINCT ?html) = 1) }}
          OPTIONAL {{ ?document eli:title ?t }}
          OPTIONAL {{ ?document dct:modified ?m }}
        }} GROUP BY ?document ORDER BY DESC(?modified)
    """)


def input_text(uri: str, predicate: str) -> str:
    """The text the service processes: the input's value of the predicate, in any graph."""
    rows = sparql(f"SELECT ?value WHERE {{ <{uri}> <{predicate}> ?value }}")
    return rows[0]["value"] if rows else ""


def annotations(source: str) -> list[dict]:
    """The candidate spans the service annotated on the decision or document, read from the AI graph."""
    rows = sparql(f"""
        PREFIX oa: <http://www.w3.org/ns/oa#>
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX prov: <http://www.w3.org/ns/prov#>
        SELECT DISTINCT ?annotation ?activity ?field ?start ?end ?text WHERE {{
          GRAPH <{AI_GRAPH}> {{
            ?annotation a oa:Annotation ;
                oa:motivatedBy oa:linking ;
                oa:hasBody [ rdf:subject <{source}> ; rdf:predicate ?field ; rdf:object ?text ] ;
                oa:hasTarget [ oa:hasSource <{source}> ;
                               oa:hasSelector [ oa:start ?start ; oa:end ?end ] ] .
            ?activity prov:generated ?annotation .
          }}
        }}
    """)
    for row in rows:
        row["start"], row["end"] = int(row["start"]), int(row["end"])
    return sorted(rows, key=lambda row: (row["start"], -row["end"]))


def delete_annotations(source: str) -> None:
    """Delete the annotations on the decision or document, so that a new task processes it again."""
    sparql_update(f"""
        PREFIX oa: <http://www.w3.org/ns/oa#>
        DELETE {{ GRAPH <{AI_GRAPH}> {{ ?annotation ?p ?o . ?body ?bp ?bo . ?target ?tp ?to . ?selector ?sp ?so .
                                       ?activity <http://www.w3.org/ns/prov#generated> ?annotation . }} }}
        WHERE {{ GRAPH <{AI_GRAPH}> {{
          ?annotation oa:hasTarget ?target ; oa:hasBody ?body ; ?p ?o .
          ?target oa:hasSource <{source}> ; ?tp ?to .
          OPTIONAL {{ ?target oa:hasSelector ?selector . ?selector ?sp ?so . }}
          ?body ?bp ?bo .
          OPTIONAL {{ ?activity <http://www.w3.org/ns/prov#generated> ?annotation . }}
        }} }}
    """)


def usage(tasks: list[str]) -> list[dict]:
    """Per task, the LLM calls it recorded in the jobs graph: their model, tokens and cost (ext:cost, in USD)."""
    if not tasks:
        return []
    return sparql(f"""
        PREFIX ext: <http://mu.semte.ch/vocabularies/ext/>
        SELECT ?task (COUNT(?call) AS ?calls) (GROUP_CONCAT(DISTINCT STR(?model); separator=", ") AS ?models)
               (SUM(?in) AS ?tokens_in) (SUM(?out) AS ?tokens_out) (SUM(COALESCE(?c, 0)) AS ?cost) WHERE {{
          VALUES ?task {{ {" ".join(f"<{t}>" for t in tasks)} }}
          GRAPH <{JOB_GRAPH}> {{
            ?task ext:performedAICall ?call .
            ?call ext:aiModel ?model ; ext:tokenIn ?in ; ext:tokenOut ?out .
            OPTIONAL {{ ?call ext:cost ?c }}
          }}
        }} GROUP BY ?task
    """)


def usage_line(row: dict) -> str:
    models = ", ".join(m.rsplit("#", 1)[-1] for m in row["models"].split(", "))
    cost = float(row["cost"])
    # The base package records a cost of 0 when it finds no pricing for the model (no ext:openrouterId)
    price = f"${cost:.4f}" if cost else "unknown (no pricing for this model)"
    return (f"Task {row['task']}: {row['calls']} LLM call(s) to {models}, {int(row['tokens_in']):,} input and "
            f"{int(row['tokens_out']):,} output tokens, cost {price}")


def task_status(task: str) -> str | None:
    rows = sparql(f"""
        SELECT ?status WHERE {{ GRAPH <{JOB_GRAPH}> {{ <{task}> <http://www.w3.org/ns/adms#status> ?status }} }}
    """)
    return rows[0]["status"].removeprefix(STATUS) if rows else None


def short(field: str) -> str:
    for namespace, prefix in PREFIXES.items():
        if field.startswith(namespace):
            return prefix + field[len(namespace):]
    return field


def label(field: str) -> str:
    """The field's name and predicate, e.g. "Kosten (m8g:hasCost)"."""
    return f"{FIELDS[field]} ({short(field)})" if field in FIELDS else short(field)


def colors(fields: list[str]) -> dict[str, str]:
    """A colour per field shown, as far apart from each other as there are fields: no two fields share a colour."""
    count = max(len(fields), 1)
    # Evenly spaced hues, handed out in steps of about a third of the circle, so that fields next to each other in
    # the legend differ most
    step = next(s for s in range(max(count // 3, 1), count + 1) if math.gcd(s, count) == 1)
    return {field: f"hsl({round((i * step % count) * 360 / count)}, 80%, {76 if i % 2 else 84}%)"
            for i, field in enumerate(fields)}


STYLE = """<style>
.spans { white-space: pre-wrap; font-family: monospace; font-size: 0.85rem; line-height: 1.6;
         margin: 0; padding: 0.5rem; }
.spans mark { padding: 0; color: inherit; cursor: help; }
.spans mark.overlap { border-bottom: 2px solid #555; }
.spans mark:hover { outline: 2px solid #333; }
.tip { position: fixed; z-index: 1000; max-width: 32rem; padding: 0.35rem 0.6rem; border-radius: 4px;
       background: #222; color: #fff; font: 0.8rem/1.4 sans-serif; white-space: pre-line; pointer-events: none; }
.legend mark { padding: 0.1rem 0.35rem; margin: 0 0.25rem 0.3rem 0; display: inline-block; border-radius: 3px; }
</style>"""

# Shows a mark's fields next to the mouse: a native title tooltip only shows after a delay, and not in every browser
TOOLTIP = """<script>
(function () {
  const tip = document.createElement("div");
  tip.className = "tip"; tip.style.display = "none"; document.body.appendChild(tip);
  document.addEventListener("mousemove", (event) => {
    const mark = event.target.closest && event.target.closest("mark[data-fields]");
    if (!mark) { tip.style.display = "none"; return; }
    tip.textContent = mark.dataset.fields;
    tip.style.left = (event.clientX + 14) + "px"; tip.style.top = (event.clientY + 14) + "px";
    tip.style.display = "block";
  });
})();
</script>"""


def highlighted(text: str, spans: list[dict], palette: dict[str, str]) -> str:
    """
    The text as HTML, with each span highlighted in the colour of its field. Spans can overlap: each piece of text
    between two span boundaries gets the colour of the shortest span over it, is underlined when there are more, and
    lists all of their fields on hover.
    """
    bounds = sorted({0, len(text)} | {s["start"] for s in spans} | {s["end"] for s in spans})
    pieces = []
    for lo, hi in zip(bounds, bounds[1:]):
        piece = html.escape(text[lo:hi])
        over = [s for s in spans if s["start"] <= lo and hi <= s["end"]]
        if not over:
            pieces.append(piece)
            continue
        inner = min(over, key=lambda s: s["end"] - s["start"])
        fields = "\n".join(dict.fromkeys(label(s["field"]) for s in over))
        pieces.append(f'<mark data-fields="{html.escape(fields)}" title="{html.escape(fields)}" '
                      f'class="{"overlap" if len(over) > 1 else ""}" '
                      f'style="background:{palette[inner["field"]]}">{piece}</mark>')
    return STYLE + '<div class="spans">' + "".join(pieces) + "</div>"


st.set_page_config(page_title="LPDC spans", layout="wide")
st.title("LPDC candidate spans")

def clear(*keys: str) -> None:
    """Clear the dropdowns with these keys: one input is shown at a time."""
    for key in keys:
        st.session_state[key] = None


places = municipalities()
place = st.selectbox("Municipality", places, format_func=lambda p: p.get("label") or p["unit"], index=None,
                     placeholder="Choose a municipality", on_change=clear, args=("decision", "document"))
if not place:
    st.stop()

# A decision or an uploaded source document: choosing one clears the other
decision_options = decisions(place["unit"])
document_options = source_documents(place["unit"])
pick_decision, pick_document = st.columns([1, 1])
decision = pick_decision.selectbox(
    f"Decision ({len(decision_options)} with one prov:value)", decision_options, index=None, key="decision",
    format_func=lambda d: f"{d.get('title', '(no title)')[:120]}  |  {d['decision']}",
    placeholder="Choose a decision", on_change=clear, args=("document",))
document = pick_document.selectbox(
    f"Uploaded source document ({len(document_options)} converted to HTML)", document_options, index=None,
    key="document",
    format_func=lambda d: f"{d.get('title', '(no title)')}  |  {d.get('modified', '')[:16].replace('T', ' ')}"
                          f"  |  {d['document']}",
    placeholder="Choose a source document", on_change=clear, args=("decision",))
if decision:
    uri, text_property = decision["decision"], TEXT_OF_DECISION
elif document:
    uri, text_property = document["document"], TEXT_OF_DOCUMENT
else:
    st.stop()
text = input_text(uri, text_property)

found = annotations(uri)
left, right = st.columns([1, 1])
if left.button("Find LPDC fields", type="primary", disabled=bool(found)):
    response = requests.post(f"{SERVICE_URL}/test/job", json={"target_nodes": [uri]}, timeout=60)
    response.raise_for_status()
    task = response.json()["task"]
    # There is no delta-notifier here: call /delta as it would, so the service processes the scheduled task
    requests.post(f"{SERVICE_URL}/delta", timeout=60).raise_for_status()
    with st.spinner(f"Task {task} is running"):
        status = None
        for _ in range(300):
            status = task_status(task)
            if status in ("success", "failed"):
                break
            time.sleep(2)
    if status != "success":
        st.error(f"Task {task} ended with status {status}; see the service logs")
    found = annotations(uri)
if found:
    right.caption("This input was processed before: a new task would skip it.")
    if right.button("Delete its annotations"):
        delete_annotations(uri)
        st.rerun()

# The fields shown, in the order of FIELDS, each with a colour of its own
shown = sorted(dict.fromkeys(s["field"] for s in found), key=lambda f: (list(FIELDS).index(f) if f in FIELDS else 99, f))
palette = colors(shown)

if found:
    st.html(STYLE + '<div class="legend">' + "".join(
        f'<mark style="background:{palette[f]}">{html.escape(label(f))}</mark>' for f in shown) + "</div>")

# In an iframe of its own, which runs the hover script (st.html does not run scripts), and in which the text's
# indented lines stay as they are (st.markdown would turn them into code blocks)
components.html(highlighted(text, found, palette) + TOOLTIP, height=650, scrolling=True)

if found:
    mismatches = [s for s in found if text[s["start"]:s["end"]] != s["text"]]
    if mismatches:
        st.warning(f"{len(mismatches)} annotations do not select their own text in this {short(text_property)}")
    for row in usage(sorted({s["activity"] for s in found})):
        st.info(usage_line(row))
    st.subheader(f"{len(found)} candidate spans")
    st.dataframe([{"field": FIELDS.get(s["field"], ""), "predicate": short(s["field"]), "start": s["start"],
                   "end": s["end"], "text": " ".join(s["text"].split())} for s in found],
                 use_container_width=True, hide_index=True)
