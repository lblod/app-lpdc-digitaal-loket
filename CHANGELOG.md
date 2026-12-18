## v0.40.0 (2026-12-15)
- Update frontend:
  - [v0.37.0](https://github.com/lblod/frontend-lpdc/blob/03a7d19d363026237cf23416970ea0234334147f/CHANGELOG.md#v0370-2026-11-30) [LPDC-1797]
- Bump lpdc-publish to [v0.22.1] (https://github.com/lblod/lpdc-publish-service/releases/tag/v0.22.1) [LPDC-1782]
- bump file-service to [v0.3.5.3](https://github.com/mu-semtech/file-service/releases/tag/v3.5.3)
- Replace the "aanvraagbaar tot/vanaf" attributes with "Geldig vanaf/tot" [LPDC-1797]
- Bump lpdc-publish to [v0.23.0] (https://github.com/lblod/lpdc-publish-service/releases/tag/v0.23.0) [LPDC-1873]
- LPDC Complete Report - Fix to keep running [LPDC-1829]

### Management
- Bump to [v0.58.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.58.0) [LPDC-1741]
- Bump to [v0.58.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.58.1) [LPDC-1838]
- Bump to [v0.59.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.59.0) [LPDC-1797]

#### Deploy notes
```
drc pull lpdc-management lpdc-publish file && drc up -d lpdc lpdc-management lpdc-publish file
drc restart resource
drc restart report-generation
```

### Decisions and HH rewrite
- Add decisions (besluit) to the data model and API [LPDC-1819]
  - Import bestuursorganen from the OP consumer and backfill them with a migration
  - Expose the bestuurseenheid -> orgaan -> orgaan in tijd -> zitting -> besluit chain

#### Deploy notes

note: configure the hh-rewrite mistral API keys in docker-compose.override.yml
```
  hh-rewrite:
    environment:
      CONFIG_PATH: "/config/config.json"
      LLM__BASE_URL: "https://api.mistral.ai/v1"
      LLM__API_KEY: "snip"
      LLM__MODEL_NAME: "deepseek-v4-1-flash-1017"
```

```
drc restart migrations && drc logs -ft --tail=200 migrations
drc restart resource cache op-public-consumer deltanotifier
drc pull identifier lpdc dashboard download-url lpdc-document-to-html-service check-url hh-rewrite && drc up -d identifier lpdc dashboard download-url lpdc-document-to-html-service check-url hh-rewrite dispatcher database
```

## v0.39.5 (2026-11-24) 
### Management
- Bump to [v0.57.4](https://github.com/lblod/lpdc-management-service/releases/tag/v0.57.4) [LPDC-1838]

### Deploy notes
The frontend is currently rolled back to 0.34.3 on the server. During deployment, restore it to the intended version (0.36.1).
```bash
drc pull lpdc lpdc-management && drc up -d lpdc lpdc-management
```

## v0.39.4 (2026-11-18)
- Fix for prefix query [LPDC-1784]

#### Deploy notes
```
drc restart migrations && drc logs -ft --tail=200 migrations
```

## v0.39.3 (2026-11-18)
- Update frontend:
  - [v0.36.1](https://github.com/lblod/frontend-lpdc/blob/0285bedb7af6cde5579b1e9ed4e20b36b44674f2/CHANGELOG.md#v0361-2026-11-04) [LDPC-1311]
  - [v0.36.0](https://github.com/lblod/frontend-lpdc/blob/64095bb4b5d89891741fd10ff3ea9f210a762435/CHANGELOG.md#v0360-2026-11-02) [LDPC-1311] [LPDC-1731] [LPDC-1783]
  - [v0.35.0](https://github.com/lblod/frontend-lpdc/blob/625d160d375206416b25a4d8e769c74547bc5daa/CHANGELOG.md#v0350-2026-09-23) [LPDC-1752]
- add missing orgs and their executing/competent levels [LPDC-1700]
- migration to lowercase the existing url protocols [LPDC-1784]
- migration to insert missing executing/competent levels for instances in ontwerp [LPDC-1787]
- Bump notification service [1.1.1](https://github.com/lblod/lpdc-email-notification-service/releases/tag/v1.1.1) [LPDC-1722]
- Bump virtuoso [LPDC-1807]

### Management
- Bump to [v0.57.2](https://github.com/lblod/lpdc-management-service/releases/tag/v0.57.2) [LPDC-1779]
- Bump to [v0.57.3](https://github.com/lblod/lpdc-management-service/releases/tag/v0.57.3) [LPDC-1784]

#### Deploy notes
```
drc restart migrations && drc logs -ft --tail=200 migrations
drc pull lpdc lpdc-management lpdc-email-notification-service && drc up -d lpdc lpdc-management lpdc-email-notification-service
```

##### Virtuoso bump
To bump virtuoso to 1.4.0, follow the following [instructions](https://github.com/redpencilio/docker-virtuoso/tree/v1.4.0#upgrading). Prior to step 3, make a new folder called toLoad under data/db/ with `mkdir -p data/db/toLoad`.

## v0.39.2 (2026-10-02)
- LPDC Complete Report - Fix to keep running [LPDC-1712]

#### Deploy notes
```bash
drc restart report-generation
```

## v0.39.1 (2026-10-01)
- LPDC Complete Report - Fix to keep running [LPDC-1712]

### Deploy notes
```bash
drc restart report-generation
```

## v0.39.0 (2026-09-22)
- Dangling instances feedbackAvailable [LPDC-1702]
- LPDC Complete Report - fix to keep it running [LPDC-1712]
- Bump frontend to version [0.33.1](https://github.com/lblod/frontend-lpdc/releases/tag/v0.33.1) [LPDC-1716]
- Bump frontend to version [0.33.2](https://github.com/lblod/frontend-lpdc/releases/tag/v0.33.2) [LPDC-1710] [LPDC-1713] [LPDC-1672]
- store the datetime of the notification subscription creation/modified [LPDC-1710]
- Bump notification service [1.0.6](https://github.com/lblod/lpdc-email-notification-service/releases/tag/v1.0.6) [LPDC-1723]
- Bump notification service [1.1.0](https://github.com/lblod/lpdc-email-notification-service/releases/tag/v1.1.0) [LPDC-1724] [LPDC-1680]
- Bump frontend to version [0.34.0](https://github.com/lblod/frontend-lpdc/releases/tag/v0.34.0) [LPDC-1655] [LPDC-1680]
- Bump frontend to version [0.34.1](https://github.com/lblod/frontend-lpdc/releases/tag/v0.34.1) [LPDC-641]
- authorise remaining ocmw's to publish via ldes (bct) [LPDC-1725]
- Bump frontend to version [0.34.2](https://github.com/lblod/frontend-lpdc/releases/tag/v0.34.2) [LPDC-1740]
- Bump frontend to version [0.34.3](https://github.com/lblod/frontend-lpdc/releases/tag/v0.34.3)

### Management
- Bump to [v0.57.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.57.0) [LPDC-1655] [LPDC-1680]
- Bump to [v0.57.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.57.1) [LPDC-1499]

#### Deploy notes
```bash
drc restart migrations && drc logs -ft --tail=200 migrations # wait for all migrations to run
drc pull lpdc lpdc-management lpdc-email-notification-service && drc up -d lpdc lpdc-management lpdc-email-notification-service db-cleanup
drc restart report-generation resource deltanotifier
```

add local migration on prod to retry the ocmw bct markers

## v0.38.0 (2026-08-14)
- LPDC dashboard - report all fields does not run anymore [LPDC-1685]
- Bump frontend to version [0.33.0](https://github.com/lblod/frontend-lpdc/releases/tag/v0.33.0) [LPDC-1668]

### Management
- Bump to [v0.56.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.56.1) [LPDC-1693]
- Bump to [v0.56.2](https://github.com/lblod/lpdc-management-service/releases/tag/v0.56.2) [LPDC-1699]
- Bump to [v0.56.3](https://github.com/lblod/lpdc-management-service/releases/tag/v0.56.3) [LPDC-1707]
- Bump to [v0.56.4](https://github.com/lblod/lpdc-management-service/releases/tag/v0.56.4) [LPDC-1721]

### Email notification service
- MVP version: Notifications front end for LPDC [LPDC-1657]
- Finalize notifications front end for LPDC [LPDC-1668]
- New service for notifications [LPDC-1656]
- handle adhoc/instant notifications [LPDC-1673]
- Finalize Notifications backend [LPDC-1675]
- Implementation of notification rules [LPDC-1659]
- LPDC notification - report 2 times a year [LPDC-1676]
- LPDC Notifiaction BE - Review fixes [LPDC-1686]
- LPDC Statusreport - send to bestuurseenheden [LPDC-1681]

#### Deploy notes
##### All environments
```yml
  lpdc-email-notification-service:
    environment:
      ENABLE_STATUSREPORT_NOTIFICATIONS: "false" # only set to true on PROD
      LPDC_URL: "https://test.lpdc.lokaalbestuur.lblod.info" # update URL depending on env
      IPDC_URL: "https://productcatalogus.ipdc.tni-vlaanderen.be" # update URL depending on env
      FROM_EMAIL_ADDRESS: "LPDC TEST <lblod-loket-qa@semantic.works>" # update depending on env, check deliver-email-service
```

```bash
drc restart migrations && drc logs -ft --tail=200 migrations # wait for all migrations to run
drc restart resource dispatcher cache database deltanotifier
drc up -d lpdc-email-notification-service dashboard
drc pull lpdc lpdc-management deliver-email-service && drc up -d lpdc lpdc-management deliver-email-service
```

### Deploy notes
```
drc restart report-generation
```

## v0.37.3 (2026-08-03)
- Bump frontend to version [0.32.0](https://github.com/lblod/frontend-lpdc/releases/tag/v0.32.0) [LPDC-1688]
### Management
- Bump to [v0.56.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.56.0) [LPDC-1698] [LPDC-1692]

#### All environments
*lpdc-management retry snapshot processing migration:*
```
PREFIX schema: <http://schema.org/>
PREFIX ext: <http://mu.semte.ch/vocabularies/ext/>
PREFIX lpdcExt: <https://productencatalogus.data.vlaanderen.be/ns/ipdc-lpdc#>
DELETE { GRAPH ?g { ?m ?p ?o } }
WHERE {
  GRAPH ?g {
    ?m a lpdcExt:VersionedLdesSnapshotProcessedMarker .
    ?m schema:status "failed" .
    ?m schema:dateCreated ?date ;
       schema:error ?error .
    ?m ?p ?o .
  }
  FILTER(STRSTARTS(STR(?g), "http://mu.semte.ch/graphs/lpdc/instancesnapshots"))
  FILTER(?date > "2026-07-14T14:06:05.210Z"^^xsd:dateTime)
}
```

### Deploy notes
```bash
drc pull lpdc lpdc-management && drc up -d lpdc lpdc-management
```

## v0.37.2 (2026-07-23)
- Add option to turn herziening nodig off. To turn this on put DISABLE_REVIEW_STATUS_UPDATES: "true" in docker-compose.override [LPDC-1650]
- Add a script to delete the inaccurate herziening nodig labels [LPDC-1638]
- Bump acmidm-login-service to `v0.13.0` [LPDC-1645]
- Bump lpdc-feedback-management-service to `v1.0.5` [LPDC-1665]
- Consume and store the bestuurseenheid email address from OP [LPDC-1658]
### Frontend
- Bump to [v0.31.0](https://github.com/lblod/frontend-lpdc/releases/tag/v0.31.0) [LPDC-1479] [LPDC-1636]

### Management
- Bump to [v0.54.2](https://github.com/lblod/lpdc-management-service/releases/tag/v0.54.2) [LPDC-1644]
- Bump to [v0.54.3](https://github.com/lblod/lpdc-management-service/releases/tag/v0.54.3) [LPDC-1661]
- Bump to [v0.54.4](https://github.com/lblod/lpdc-management-service/releases/tag/v0.54.4) [LPDC-1650]
- Bump to [v0.55.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.55.0) [LPDC-1638]
- Bump acm-login service [DL-7346]
- Bump to [v0.55.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.55.1) [LPDC-1662]

### Deploy notes

```
drc pull lpdc lpdc-management login-lpdc login-dashboard lpdc-feedback-management-service && drc up -d lpdc lpdc-management login-lpdc login-dashboard lpdc-feedback-management-service
drc restart migrations op-public-consumer
```
#### Management inaccurate herziening nodig
```bash
drc exec -it lpdc-management sh
cd app/migration-scripts/herziening-nodig-delete
npm install --include=dev && SPARQL_URL=http://virtuoso:8890/sparql npm start
```

## v0.37.1 (2026-05-22)
- Herziening nodig toggle [LPDC-1650]. To avoid deploying everything untested [LPDC-1661]. To turn this on put DISABLE_REVIEW_STATUS_UPDATES: "true" in docker-compose.override

### Deploy notes
```bash
drc pull lpdc-management && drc up -d lpdc-management 
```

## v0.37.0 (2026-05-04)
- Run LPDC Complete Report sequentially [LPDC-1631]
- Mail if sending instance fails [LPDC-1627]
- LPDC rapporten - downloads are json files instead of csv [LPDC-1637]

### Frontend
- Bump to [v0.30.0](https://github.com/lblod/frontend-lpdc/releases/tag/v0.30.0) [LPDC-1619]

### Management
- Bump to [v0.54.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.54.0) [LPDC-1619]
- Bump to [v0.54.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.54.1) [LPDC-1088]

### Deploy notes
```bash
drc restart report-generation error-alert deltanotifier migrations dispatcher
drc pull lpdc lpdc-management lpdc-publish dashboard file && drc up -d lpdc lpdc-management lpdc-publish dashboard file
```

### Database

- Swap mu-auth for sparql-parser [DL-6568]

### Deploy notes

#### Production only

In `docker-compose.override.yml`, ensure:

```
  resource:
    environment:
      LISP_DYNAMIC_SPACE_SIZE: "8192" # 1GB by default, increase to 8GB on systems with a lot of data
  database:
    environment:
      LISP_DYNAMIC_SPACE_SIZE: 8192
```

The `LISP_DYNAMIC_SPACE_SIZE` should be increased to 8192 in both services.

#### All environments

```bash
drc up -d database resource
```

- Update LDES consumer images to [`feature-custom-member-processing`](https://github.com/redpencilio/ldes-consumer-service/pull/57) tag [LPDC-1629]
  * This update contains a refactor of the state management: state is now persisted through a LevelDB database instead of a json file
  * The LDES feeds will need to be reingested

### Deploy notes
Bring the ldes consumers down:
```bash
drc down ldes-consumer-instancesnapshot-bct ldes-consumer-instancesnapshot-gent ldes-consumer-conceptsnapshot-ipdc ldes-consumer-feedbacksnapshot-ipdc
```
```bash
# Delete the states of the 4 consumers
rm -rf ./data/ldes-consumer-instancesnapshot-bct
rm -rf ./data/ldes-consumer-instancesnapshot-gent
rm -rf ./data/ldes-consumer-instancesnapshot-ipdc
rm -rf ./data/ldes-consumer-feedbacksnapshot-ipdc

# Start the consumers again + feedback service
drc up -d ldes-consumer-instancesnapshot-bct ldes-consumer-instancesnapshot-gent ldes-consumer-conceptsnapshot-ipdc ldes-consumer-feedbacksnapshot-ipdc lpdc-feedback-management-service
```

The state of the consumers will no longer be a json file, but a LevelDB folder.
Ensure the 3 consumers have successfully ingested their feeds.
Both the `lpdc-management` and `lpdc-feedback-management-service` should not need to process the ingested data, as they have already processed it in the past.

Note: ingestion of the Gent feed will take a while, some babysitting might be required.

## v0.36.0 (2026-04-07)

- Cleanup inactive spatials [LPDC-1598]
- Bump lpdc-publish to [v0.21.0] (https://github.com/lblod/lpdc-publish-service/releases/tag/v0.21.0) [LPDC-1546]
- Update frontend to version [0.29.1](https://github.com/lblod/frontend-lpdc/releases/tag/v0.29.1) [LPDC-1612]

### New Link UX

- Update `lpdc-management` service to version 0.53.0 [LPDC-1367]
- Update frontend to version 0.28.1 [LPDC-1367]

### Feedback

- Set up Mu-CL & Mu-auth [LPDC-1287]
- Add flag "Feedback available" to instance that has feedback with status open [LPDC-1569]
- Consume feedback instances from LDES LPDC [LPDC-1286]
- lpdc-feedback-management-service [LPDC-1579] 
- Sync back: publish [LPDC-1580]
- LDES ingest [LPDC-1578]
- Build report on feedback functionality [LPDC-1294]
- Update frontend to version 0.28.2 [LPDC-1615] [LPDC-1602]
- Remove https to http conversion code when ipdc made their changes [LPDC-1604]
- Write documentation [LPDC-1296]
- Update frontend to version 0.29.0 [LPDC-1622] [LPDC-1623]
- added mail notification when feedback fails to publish [LPDC-1611]

### Deploy notes
`docker-compose.override.yml`
```yml
ldes-consumer-feedbacksnapshot-ipdc:
  environment:
    LDES_ENDPOINT_VIEW: "https://ipdc-ldes-mirror.lblod.info/feedbacksnapshots/1" # or "https://qa.ipdc-ldes-mirror.lblod.info/feedbacksnapshots/1"
    LDES_ENDPOINT_HEADERS: >
      { "Authorization": "insert base encoded credentials" }

lpdc-feedback-management-service:
  environment:
    IPDC_JSON_ENDPOINT: 'https://api.ipdc.vlaanderen.be/publicaties/abb/feedback/antwoord' # or "https://api.ipdc.tni-vlaanderen.be/publicatie/abb/feedback/antwoord"
    IPDC_X_API_KEY: 'insert api key for ipdc'
```

Set the correct `deliver-email-service` and `error-alert` env variables, copy from loket

```bash
drc restart migrations && drc logs -ft --tail=200 migrations # wait for all migrations to run
drc restart resource dispatcher cache database deltanotifier report-generation
drc up -d ldes-consumer-feedbacksnapshot-ipdc lpdc-feedback-management-service error-alert deliver-email-service
drc pull lpdc-publish lpdc lpdc-management && drc up -d lpdc-publish lpdc lpdc-management
```

## v0.35.0 (2026-02-24)

### `ldes-consumer-conceptsnapshot-ipdc`

- Update to `redpencil/ldes-consumer:feature-dont-persist-unemitted-members-in-state`

### `ldes-consumer-instancesnapshot-gent`

- Update to `redpencil/ldes-consumer:feature-dont-persist-unemitted-members-in-state`

### `ldes-consumer-instancesnapshot-bct`

- Update to `redpencil/ldes-consumer:feature-dont-persist-unemitted-members-in-state`

### `lpdc-management`

- Update to `lblod/lpdc-management-service:0.52.0`

### Frontend

- Bump to [v0.27.1](https://github.com/lblod/frontend-lpdc/releases/tag/v0.27.0) [LPDC-1457] [LPDC-1012] [LPDC-1581]

### Management

- Bump to [v0.52.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.52.1) [LPDC-1012] [LPDC-1559]

### Deploy notes

`docker-compose.override.yml`
```yml
ldes-consumer-conceptsnapshot-ipdc:
  environment:
    LDES_ENDPOINT_VIEW: "https://ipdc-ldes-mirror.lblod.info/conceptsnapshots/1" # or "https://qa.ipdc-ldes-mirror.lblod.info/conceptsnapshots/1"
```

```bash
drc down ldes-consumer-conceptsnapshot-ipdc ldes-consumer-instancesnapshot-gent ldes-consumer-instancesnapshot-bct
rm -rf ./data/ldes-consumer-instancesnapshot-bct
rm -rf ./data/ldes-consumer-instancesnapshot-gent
drc up ldes-consumer-conceptsnapshot-ipdc ldes-consumer-instancesnapshot-gent ldes-consumer-instancesnapshot-bct -d
## Check if the 3 ldes-consumers are correctly consuming the feeds
drc pull lpdc lpdc-management && drc up -d lpdc lpdc-management
## The lpdc-management probably does not need to process any new instances/concepts
```

## v0.34.0 (2026-02-05)
### Frontend

- Bump to [v0.26.0](https://github.com/lblod/frontend-lpdc/releases/tag/v0.26.0) [LPDC-1498]

### Deploy notes

```bash
drc pull lpdc && drc up -d lpdc
```

Fill-in the following environment variables in the `docker-compose.override.yml`

`conceptsnapshot-ipdc-proxy`:
- `API_URL`
- `API_KEY`

`ldes-consumer-conceptsnapshot-ipdc`:
- `LDES_POLLING_INTERVAL`

`ldes-consumer-instancesnapshot-gent`:
- `LDES_ENDPOINT_VIEW`
- `LDES_POLLING_INTERVAL`

`ldes-consumer-instancesnapshot-bct`:
- `LDES_ENDPOINT_VIEW`
- `LDES_POLLING_INTERVAL`

```bash
# Reset LDES feeds
rm -rf data/ldes-consumer-instancesnapshot-bct
rm -rf data/ldes-consumer-instancesnapshot-gent
rm -rf data/ldes-consumer-conceptsnapshot-ipdc

drcu ldes-consumer-instancesnapshot-bct ldes-consumer-instancesnapshot-gent ldes-consumer-conceptsnapshot-ipdc conceptsnapshot-ipdc-proxy

# Ensure LDES feeds consume their respective feeds successfully

# Ensure lpdc-management service processing incoming conceptsnapshots and instancesnapshots correctly (this typically takes a while)

```

## v0.33.1 (2026-01-20)
### Frontend

- Bump to [v0.25.2](https://github.com/lblod/frontend-lpdc/releases/tag/v0.25.2) [LPDC-1500]

### Management

- Bump to [v0.51.3](https://github.com/lblod/lpdc-management-service/releases/tag/v0.51.3) [LPDC-1500]

### Backend

- split up lpdcReport 'all fields' [LPDC-1557]

### Deploy notes

```
drc pull lpdc lpdc-management && drc up -d lpdc lpdc-management
drc restart report-generation
```

## v0.33.0 (2025-12-23)
### Backend

- Bump lpdc-publish to [v0.20.1] (https://github.com/lblod/lpdc-publish-service/releases/tag/v0.20.1) [LPDC-1514 & LPDC-1515]

### Frontend

- Bump to [v0.25.1](https://github.com/lblod/frontend-lpdc/releases/tag/v0.25.1) [LPDC-1496]

### Management

- Bump to [v0.51.2](https://github.com/lblod/lpdc-management-service/releases/tag/v0.51.2) [LPDC-1496] [LPDC-1513]

### Deploy notes

```
drc pull lpdc lpdc-management lpdc-publish && drc up -d lpdc lpdc-management lpdc-publish
```

## v0.32.0 (2025-12-02)
### Backend
- LPDC Complete report: Analysis of missing data [LPDC-1491]

### Deploy notes

```
drc restart report-generation
```

## v0.31.2 (2025-11-20)
### Backend
- Address and symbol query fix in report[LPDC-1490]

### Deploy notes

```
drc restart report-generation
```

## v0.31.1 (2025-11-05)
### Backend
 - Virtuoso config was complelety off. Fixed this.
  - Allow organizations of classification "Agentschap Binnenlands Bestuur" to be consumed into LPDC [LPDC-1502]
### Deploy instructions
#### Virtuoso
```
drc exec virtuoso bash
isql-v
exec('checkpoint');
exit;
exit;
drc restart virtuoso
```
#### OP consumer

```
drc restart op-public-consumer migrations
```

## v0.31.0 (2025-11-05)
### Frontend
- Bump to [v0.25.0](https://github.com/lblod/frontend-lpdc/blob/e66c371b829d70ec72f76dc47a345b3605c45a68/CHANGELOG.md#v0250-2025-10-14) [LPDC-1074]
- Bump to [v0.24.5](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0245-2025-10-13) [LPDC-1441]

### Backend
- Introduce sync with OP [LPDC-1451]

### Deploy notes
Update docker-compose.override.yml to add the config of op-public-consumer:
```
  op-public-consumer:
    environment:
      DCR_SYNC_BASE_URL: "https://dev.organisaties.abb.lblod.info" # For DEV
      DCR_SYNC_BASE_URL: "https://organisaties.abb.lblod.info" # For QA
      DCR_SYNC_BASE_URL: "https://organisaties.abb.vlaanderen.be" # For PROD
      DCR_LANDING_ZONE_DATABASE: "virtuoso"
      DCR_REMAPPING_DATABASE: "virtuoso"
      DCR_DISABLE_DELTA_INGEST: "true"
      DCR_DISABLE_INITIAL_SYNC: "false"
```

Then run
```
drc pull lpdc; drc up -d lpdc
drc restart migrations; drc logs -ft --tail=200 migrations # wait for all migrations to run
drc up -d op-public-consumer; drc logs -ft --tail=200 op-public-consumer # wait for the initial sync to complete
```

Update the docker-compose.override.yml again:
```
  op-public-consumer:
    environment:
      DCR_SYNC_BASE_URL: "https://dev.organisaties.abb.lblod.info" # For DEV
      DCR_SYNC_BASE_URL: "https://organisaties.abb.lblod.info" # For QA
      DCR_SYNC_BASE_URL: "https://organisaties.abb.vlaanderen.be" # For PROD
      DCR_LANDING_ZONE_DATABASE: "database"
      DCR_REMAPPING_DATABASE: "database"
      DCR_DISABLE_DELTA_INGEST: "false"
      DCR_DISABLE_INITIAL_SYNC: "false"
```

And finally, run:
```
drc up -d
# Wait for the op-public-consumer to ingest all it needs to ingest
drc exec db-cleanup curl -X GET "http://localhost/runCronJob?cronJobID=38887a85-dba2-4edc-9298-ae87c82bc662"
drc exec db-cleanup curl -X GET "http://localhost/runCronJob?cronJobID=f5ac21ba-5672-43cd-855f-b57f560f50dg"
# you might need to run this one about 5 times to test the creation of products in newly added admin units, because especially on DEV many concepts need to be linked to the new besturen. Otherwise, let the cron job do its work and in a few hours it should be ready!
# the last query takes a little while to execute, but it should come through without timeouts
```

## v0.30.0 (2025-10-08)
### Frontend

- Bump to [v0.24.4](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#rocket-enhancement) [LPDC-1378]

### Management

- Bump to [v0.50.6](https://github.com/lblod/lpdc-management-service/releases/tag/v0.50.6) [LPDC-1402]

### Backend
- Ensure restart directive is set for lpdc-management [DL-6508]
- Migration to cleanup empty contactpoints [DL-6752]

### Deploy notes

```
drc pull lpdc lpdc-management; drc up -d lpdc lpdc-management
```

## v0.29.1 (2025-08-01)
### Backend
- Migration for Riemst generated by using the transfer-instances service from lpdc-management. Ask Felix/Kike to help. [LPDC-1440]

### Deploy notes
#### Migration OCMW Riemst to Gemeente Riemst
Generate the environment-specific migrations to archive and transfer the Riemst product instances following these [instructions](https://github.com/lblod/lpdc-management-service/blob/master/migration-scripts/transfer-instances/readme.md) and place these migrations in the `config/migrations/local/` folder.

Important to note here
- You need to generate the migrations within the lpdc-management container, then copy them to the folder mentioned above within the app.
- After the normal `npm install`, you need to also run `npm install -g --save-dev ts-node typescript`.
- For this migration we want to keep the current Competent Authority and Executing Authority, so run `npm run transfer-instances` and `npm run archive-instances`

Once everything is done:
- `drc restart migrations; drc logs -ft --tail=200 migrations`


## v0.29.0 (2025-07-31)

### Frontend

- Bump to [v0.24.2](https://github.com/lblod/frontend-lpdc/blob/master/CHANGELOG.md#v0242-2025-07-14)
- Bump to [v0.24.3](https://github.com/lblod/frontend-lpdc/blob/master/CHANGELOG.md#v0243-2025-07-29)

### Management

- Bump to [v0.50.4](https://github.com/lblod/lpdc-management-service/releases/tag/v0.50.4)
- Bump to [v0.50.5](https://github.com/lblod/lpdc-management-service/releases/tag/v0.50.5)

### Backend

- created new yourEurope codelist with only the subcategories [LPDC-1423]
- add creator and last modifier filtering [LPDC-1421]
- New report added "Overview of LPDC instances - all fields" [LPDC-1418]
- New Dashboard LPDC doesn't show most recent reports [LPDC-1448]

### Deploy notes

- `drc restart report-generation`
- `drc restart dispatcher`

#### YourEurope codelist & creator/lastmodifier filtering

```
drc restart migrations; drc logs -ft --tail=200 migrations
drc pull lpdc lpdc-management; drc up -d lpdc lpdc-management
drc restart resource cache dispatcher
```

**Cleanup of deprecated yourEurope codelist options in TEST data**

For the cleanup of test data we can add and run the following migration by creating a file in the local migrations folder `config/migrations/local/20250701153410-cleanup-deprecated-broad-your-europe-codelist-options.sparql`. This will remove all the dangling 'broad' options that are still linked in the yourEurope dropdown:

```
PREFIX dvc: <https://productencatalogus.data.vlaanderen.be/id/concept/YourEuropeCategorie/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

DELETE {
  GRAPH ?g {
    ?subject <https://productencatalogus.data.vlaanderen.be/ns/ipdc-lpdc#yourEuropeCategory> ?concept ;
             a <https://productencatalogus.data.vlaanderen.be/ns/ipdc-lpdc#InstancePublicService> .
  }
}
WHERE {
  GRAPH ?g {
    VALUES ?concept {
      dvc:Reizen
      dvc:WerkEnPensionering
      dvc:Voertuigen
      dvc:Verblijf
      dvc:OnderwijsOfStage
      dvc:Gezondheidszorg
      dvc:BurgerEnFamilieRechten
      dvc:Consumentenrechten
      dvc:BeschermingPersoonsgegevens
      dvc:Bedrijf
      dvc:Werknemers
      dvc:Belastingen
      dvc:Goederen
      dvc:Diensten
      dvc:Bedrijfsfinanciering
      dvc:Overheidsopdrachten
      dvc:GezondheidVeiligheidWerk
      dvc:ProcedureGeboorte
      dvc:ProcedureVerblijf
      dvc:ProcedureStudie
      dvc:ProcedureWerk
      dvc:ProcedureVerhuizing
      dvc:ProcedurePensionering
      dvc:ProcedureStartenExploiterenSluitenBedrijf
    }
    ?subject <https://productencatalogus.data.vlaanderen.be/ns/ipdc-lpdc#yourEuropeCategory> ?concept .
  }
}
```

## v0.28.0 (2025-07-10)

### Backend

- Enable ACM/IDM logins for the dashboard [LPDC-1413]
- Enable ACM/IDM for LPDC [LPDC-1029] ([LPDC-1405] [LPDC-1406])
- New `lpdc-management-service` with better admin support

### Deploy notes

#### Dashboard

The new dashboard requires a slightly different deploy setup. The dispatcher redirects requests to the frontend based on the host name. 

- move the VIRTUAL_HOST and LETSENCRYT_* environment variables from the dashboard to the identifier service
  > Note that the host names for the ACC and PROD dashboards will be different now.
  > ACC: https://dashboard.acc.lpdc.lokaalbestuur.lblod.info
  > PROD: http://dashboard.lpdc.lokaalbestuur.vlaanderen.be
- add the correct environment variables to the dashboard and dashboard login services (See the overrides files for examples)
- remove the mock-login service once both the dashboard and controle environments use ACM/IDM (ACC & PROD only)

Once everything is updated in the docker-compose.override.yml file you need to `up -d` and restart some services.
- `drc restart migrations; drc logs -ft --tail=200 migrations`
- `drc up -d dashboard login-dashboard identifier`
- `drc restart dispatcher`

#### LPDC

* There is a new login-lpdc service. Rename the old `login` to `login-lpdc` in
  the `docker-compose.override.yml`.
* Start the `impersonation` service  
  `docker compose up -d impersonation`
* Add the ACM/IDM client id and secret and start the new lpdc Loket frontend.  
  `drc up -d lpdc`
* New dispatcher, resource, and mu-auth rules:  
  `drc restart cache resource database dispatcher`
* New `lpdc-management-service`:  
  `drc up -d lpdc-management-service`

#### Controle

All controle-* services and config should be removed from now on. This also
includes basic-auth setup. Make sure to move and collect all `VIRTUAL_HOST` and
`LETSENCRYPT_*` variables to the `identifier`. Restart and remove services
accordingly:

    drc up -d --remove-orphans

## v0.27.3 (2025-06-20)
### Management
- Bump to [v0.50.1](https://github.com/lblod/lpdc-management-service/releases/tag/v0.50.1)
### Frontend
- Bump to [v0.22.2](https://github.com/lblod/frontend-lpdc/blob/master/CHANGELOG.md#v0222-2025-06-20)
### Deploy notes
- On ACC and PROD: bump the frontend version for the `controle` service in `docker-compose.override.yml`
#### Docker commands
- `drc pull lpdc lpdc-management; drc up -d lpdc lpdc-management`

## v0.27.2 (2025-06-13)
### Backend
- datafix: rename rename PZ Rivierenland to PZ Bornem/Puurs-Sint-Amands/Mechelen/Willebroek [LPDC-1424]
### Deploy notes
#### Docker commands
- `drc restart migrations; drc logs -ft --tail=200 migrations`

## v0.27.1 (2025-06-02)
### Frontend
- Bump to [v0.22.1](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0221-2025-05-28)
### Deploy notes
- On PROD, comment the frontend image override in `docker-compose.override.yml`
- On ACC and PROD: bump the frontend version for the `controle` service in `docker-compose.override.yml`
#### Docker instructions
- `drc pull lpdc; drc up -d lpdc`
- `drc pull controle; drc up -d controle` (only on PROD and ACC)

## v0.27.0 (2025-05-26)
### Frontend
- Bump to [v0.21.0](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0210-2025-04-10)
- Bump to [v0.21.1](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0211-2025-04-15)
- Bump to [v0.22.0](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0220-2025-05-16)
### Management
- Bump to [v0.49.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.49.0)
- Bump to [v0.50.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.50.0)
### Backend
- datafix: disable municipality merger labels for product instances [LPDC-1403]
- added the competency and executing level to all the orgs with a migration [LPDC-1278]
- Bump `frontend` and `lpdc-management` to add validation before saving between authority levels and authorities [LPDC-1278]
- Additional reports to monitor for authorities without levels [LPDC-1393]
- datafix: delete triples with empty values for contact point URLs and address box numbers [LPDC-1297]
- bump BCT and Ghent LDES consumer to new version [LPDC-1414]
- add creator and lastmodifier user for publicServices [LPDC-1359]
### Deploy notes
- On ACC and PROD: bump the frontend version for the `controle` service in `docker-compose.override.yml`
- On TEST and PROD: In the `docker-compose.override.yml` for `ldes-consumer-instancesnapshot-gent`, remove the `LDES_STREAM` entry, rename `LDES_LOGGING_LEVEL` to `LOG_LEVEL`, and update `LDES_ENDPOINT_VIEW` to
  + TEST: "https://ldes.qa.stad.gent/ldes/lpdc/by-page"
  + PROD: "https://ldes.stad.gent/ldes/lpdc/by-page"
#### Docker instructions
- `drc restart migrations; drc logs -ft --tail=200 migrations`
- `drc pull lpdc lpdc-management; drc up -d lpdc lpdc-management`
- `drc pull report-generation; drc up -d report-generation`
- `drc restart resource cache`
- `drc pull ldes-consumer-instancesnapshot-bct; drc up -d ldes-consumer-instancesnapshot-bct`
- `drc pull ldes-consumer-instancesnapshot-gent; drc up -d ldes-consumer-instancesnapshot-gent`

## v0.26.1 (2025-04-04)
### Backend
- datafix: ensure all resources in IPDCOrganisaties concept scheme have the type `skos:Concept`
### Deploy notes
#### Docker commands
- `drc restart migrations; drc logs -ft --tail=200 migrations`

## v0.26.0 (2025-03-28)
### Frontend
- Bump to [v0.20.0](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0200-2025-03-04)
### Management
- Bump to [v0.48.0](https://github.com/lblod/lpdc-management-service/releases/tag/v0.48.0)
### Backend
- Bump `frontend` and `lpdc-management` to add the merger feature flag (LPDC-1339)
- Disable cache on public service concepts route [LPDC-1370]
- Bump the BCT LDES consumer to a tagged version
- Bump `lpdc-managament` adding extra validations on incoming instance snapshots [LPDC-1301]
- datafix: link active organisations to new spatials [LPDC-1383]
### Deploy notes
- On ACC and PROD: bump the frontend version for the `controle` service in `docker-compose.override.yml`
#### Docker commands
- `drc pull lpdc lpdc-management; drc up -d lpdc lpdc-management`
- `drc restart dispatcher`
- `drc pull ldes-consumer-instancesnapshot-bct; drc up -d ldes-consumer-instancesnapshot-bct`
- `drc restart migrations; drc logs -ft --tail=200 migrations`
- On ACC and PROD: `drc up -d controle`

## v0.25.1 (2025-02-25)
### Backend
- Persist state for LDES consumer
#### Docker commands
- `drc pull ldes-consumer-instancesnapshot-bct; drc up -d ldes-consumer-instancesnapshot-bct`

## v0.25.0 (2025-02-25)
### Backend
- Add an LDES consumer for BCT to support additional integrating organisations  [LPDC-1324]
### Deploy instructions
- To enable the LDES consumer for BCT set the correct `LDES_ENDPOINT_VIEW` in the environment's `docker-compose.override.yaml`. Ensure the migration adding data to the authorisation graph is executed before starting the LDES consumer.
#### Docker commands
- `drc restart migrations; drc logs -ft --tail=200 migrations`
- `drc pull ldes-consumer-instancesnapshot-bct; drc up -d ldes-consumer-instancesnapshot-bct`

## v0.24.0 (2025-02-10)
### Backend
- Archive product instances for merged municipalities and OCMWs (LPDC-1317)
- Add organisation statuses from OP (LPDC-1340)
- Bump `lpdc-management` service to v0.46.2 that no longer allows publishing  product instances linked to old organisations (LPDC-1335)
- Add `District Borsbeek` (LPDC-1336)
### Deploy instructions
Generate the environment-specific migrations to archive product instances following these [instructions](https://github.com/lblod/lpdc-management-service/blob/development/migration-scripts/transfer-instances/readme.md#transfer-instances) and place these migrations in the `config/migrations/local/` folder.
#### Docker commands
- `drc restart migrations; drc logs -ft --tail=200 migrations`
- `drc pull lpdc-management; drc up -d lpdc-management`

## v0.23.2 (2024-12-17)
### Backend
- Rename municipalities and OCMWs for 2025 municipality mergers (LPDC-1331)
### Deploy instructions
- Execute the migration to update the organisation names
#### Docker commands
- `drc restart migrations; drc logs -ft --tail=200 migrations`

## v0.23.1 (2024-12-03)
### Backend
- Fix: prefill geographical scope field for merged organisations (LPDC-1332)
### Deploy instructions
- Execute the migration to insert the missing werkingsgebieden
#### Docker commands
- `drc restart migrations; drc logs -ft --tail=200 migrations`

## v0.23.0 (2024-11-28)
### Frontend
- [v0.19.0](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0190-2024-11-28) (LPDC-1318)
### Backend
- Bump `frontend`
- Bump `lpdc-management` to v0.45.0 to allow publishing product instances with the merger label enabled (LPDC-1318)
### Deploy Notes
- Add local migrations to transfer product instances in the context of the 2025 municipality mergers, see the [script's README](https://github.com/lblod/lpdc-management-service/blob/development/migration-scripts/transfer-instances/readme.md#transfer-instances) for details.
- On ACC and PROD: bump the frontend version for the `controle` service in `docker-compose.override.yml`
#### Docker Commands
- `drc up -d lpdc lpdc-management`
- On ACC and PROD: `drc up -d controle`
- `drc restart migrations; drc logs -ft --tail=200 migrations`

## v0.22.0 (2024-11-25)
### Backend
- Add `mock-login` accounts for the new fusies. (LPDC-1291)
- Add new NUTS 2024 codelist.
- Bump `lpdc-management`.
### Deploy instructions
#### Docker Commands
- `drc up -d lpdc-management`
- `drc restart migrations && drc logs -ft --tail=200 migrations`

## v0.21.6 (2024-09-06)
### Backend
- Remove duplicate URI for IBEG. (DL-5770)
- Bump `mu-cl-resources` to `v1.24.0`. (LPDC-1303)
### Deploy instructions
- Remove `mu-cl-resources` override from `docker-compose.override.yml`.
#### Docker Commands
- `drc restart migrations && drc logs -ft --tail=200 migrations`
- `drc restart resource cache`
- `drc up -d lpdc-management`: Previous version was not deployed, so this command has not been run yet.

## v0.21.5 (2024-08-24)
### Backend
- `lpcd-management-service` bumped to v0.44.2 to prevent overriding competent authorities when that field is empty in the concept (LPDC-1255)
### Deploy instructions
#### Docker commands
- `drc up -d lpdc-management`

## v0.21.3 (2024-08-08)
### Frontend
- [v0.18.4](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0184-2024-08-08) (LPDC-1282)

### Deploy instructions
#### Docker commands
- `drc up -d lpdc`

## v0.21.2 (2024-08-07)
### Frontend
- [v0.18.3](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0183-2024-08-07) (LPDC-1282)
- [v0.18.2](https://github.com/lblod/frontend-lpdc/blob/development/CHANGELOG.md#v0182-2024-08-05) (LPDC-1270, LPDC-1276)

### Deploy instructions
#### Docker commands
- `drc up -d lpdc`
