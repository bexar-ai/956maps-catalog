# USACE National Inventory of Dams (NID) — Cameron County

**[Open in data browser](https://956maps.com/#/environment-and-water/usace-nid-dams/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. Army Corps of Engineers National Inventory of Dams (NID) structures in Cameron County, Texas (42 dams, reservoirs, resaca control structures, and irrigation/flood-control impoundments with hazard classification, storage capacity, dam height, and year completed).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usace-nid-dams/usace-nid-dams.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Object ID (source field `OBJECTID`). |
| `NIDID` | `VARCHAR` | 0.0% | National Inventory of Dams ID (NID ID) (source field `NIDID`). |
| `OTHER_STRUCTURE_ID` | `INTEGER` | 100.0% | Other Structure ID (source field `OTHER_STRUCTURE_ID`). |
| `FEDERAL_ID` | `VARCHAR` | 0.0% | Federal ID (source field `FEDERAL_ID`). |
| `DATA_UPDATED` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Data Last Updated (source field `DATA_UPDATED`). |
| `NAME` | `VARCHAR` | 0.0% | Dam Name (source field `NAME`). |
| `OWNER_TYPES` | `VARCHAR` | 0.0% | Owner Types (source field `OWNER_TYPES`). |
| `PRIMARY_OWNER_TYPE` | `VARCHAR` | 0.0% | Primary Owner Type (source field `PRIMARY_OWNER_TYPE`). |
| `STATE_FED_AGENCY` | `VARCHAR` | 2.38% | State or Federal Agency ID (source field `STATE_FED_AGENCY`). |
| `NUMBER_ASSOCIATED_STRUCTURES` | `BIGINT` | 0.0% | Number of Associated Structures (source field `NUMBER_ASSOCIATED_STRUCTURES`). |
| `DESIGNER_NAMES` | `VARCHAR` | 11.9% | Designer Names (source field `DESIGNER_NAMES`). |
| `NON_FED_ON_FED` | `VARCHAR` | 0.0% | Non-Federal Dam on Federal Property (source field `NON_FED_ON_FED`). |
| `STATE_REGULATED` | `VARCHAR` | 2.38% | State Regulated Dam (source field `STATE_REGULATED`). |
| `STATE_JURISDICTION` | `VARCHAR` | 0.0% | State Jurisdictional Dam (source field `STATE_JURISDICTION`). |
| `STATE_REGULATORY_AGENCY` | `VARCHAR` | 0.0% | State Regulatory Agency (source field `STATE_REGULATORY_AGENCY`). |
| `STATE_PERMITTING` | `VARCHAR` | 0.0% | State Permitting Authority (source field `STATE_PERMITTING`). |
| `STATE_INSPECTION` | `VARCHAR` | 0.0% | State Inspection Authority (source field `STATE_INSPECTION`). |
| `STATE_ENFORCEMENT` | `VARCHAR` | 0.0% | State Enforcement Authority (source field `STATE_ENFORCEMENT`). |
| `PRIMARY_SOURCE_AGENCY` | `VARCHAR` | 0.0% | Source Agency (source field `PRIMARY_SOURCE_AGENCY`). |
| `LATITUDE` | `DOUBLE` | 0.0% | Latitude (North–South) (source field `LATITUDE`). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Longitude (East–West) (source field `LONGITUDE`). |
| `STATE` | `VARCHAR` | 0.0% | State or Territory (source field `STATE`). |
| `COUNTYSTATE` | `VARCHAR` | 0.0% | County and State (source field `COUNTYSTATE`). |
| `CITY` | `VARCHAR` | 88.1% | Nearest City or Town (source field `CITY`). |
| `DISTANCE` | `DOUBLE` | 88.1% | Distance to Nearest City/Town (Miles) (source field `DISTANCE`). |
| `RIVER_OR_STREAM` | `VARCHAR` | 0.0% | River or Stream (source field `RIVER_OR_STREAM`). |
| `CONGDIST` | `VARCHAR` | 0.0% | Congressional Representative District (source field `CONGDIST`). |
| `CONG_REPRESNTATIVE` | `VARCHAR` | 0.0% | Congressional Representative (source field `CONG_REPRESNTATIVE`). |
| `FED_AGENCY_OWNERS` | `VARCHAR` | 88.1% | Federal Agency Owner (source field `FED_AGENCY_OWNERS`). |
| `FED_AGENCY_FUNDINGS` | `INTEGER` | 100.0% | Federal Agency Involvement in Funding (source field `FED_AGENCY_FUNDINGS`). |
| `FED_AGENCY_DESIGNERS` | `VARCHAR` | 88.1% | Federal Agency Involvement in Design (source field `FED_AGENCY_DESIGNERS`). |
| `FED_AGENCY_CONSTRUCTIONS` | `VARCHAR` | 88.1% | Federal Agency Involvement in Construction (source field `FED_AGENCY_CONSTRUCTIONS`). |
| `FED_AGENCY_REGULATORIES` | `VARCHAR` | 88.1% | Federal Agency Involvement in Regulatory (source field `FED_AGENCY_REGULATORIES`). |
| `FED_AGENCY_INSPECTIONS` | `VARCHAR` | 88.1% | Federal Agency Involvement in Inspection (source field `FED_AGENCY_INSPECTIONS`). |
| `FED_AGENCY_OPERATIONS` | `VARCHAR` | 88.1% | Federal Agency Involvement in Operation (source field `FED_AGENCY_OPERATIONS`). |
| `FED_AGENCY_OTHERS` | `INTEGER` | 100.0% | Federal Agency Involvement – Other (source field `FED_AGENCY_OTHERS`). |
| `PRIMARY_PURPOSE` | `VARCHAR` | 0.0% | Primary Purpose (source field `PRIMARY_PURPOSE`). |
| `PURPOSES` | `VARCHAR` | 0.0% | Purposes (source field `PURPOSES`). |
| `PRIMARY_DAM_TYPE` | `VARCHAR` | 0.0% | Primary Dam Type (source field `PRIMARY_DAM_TYPE`). |
| `DAM_TYPES` | `VARCHAR` | 0.0% | Dam Types (source field `DAM_TYPES`). |
| `CORE_TYPES` | `VARCHAR` | 61.9% | Core Types (source field `CORE_TYPES`). |
| `FOUNDATIONS` | `VARCHAR` | 59.52% | The material upon which dam is founded (source field `FOUNDATIONS`). |
| `DAM_HEIGHT` | `BIGINT` | 0.0% | Dam Height (feet) (source field `DAM_HEIGHT`). |
| `HYDRAULIC_HEIGHT` | `BIGINT` | 0.0% | Hydraulic Height (feet) (source field `HYDRAULIC_HEIGHT`). |
| `STRUCTURAL_HEIGHT` | `DOUBLE` | 88.1% | Structural Height (feet) (source field `STRUCTURAL_HEIGHT`). |
| `NID_HEIGHT` | `BIGINT` | 0.0% | National Inventory of Dams (NID) Height (source field `NID_HEIGHT`). |
| `DAM_LENGTH` | `DOUBLE` | 2.38% | Dam Length (feet) (source field `DAM_LENGTH`). |
| `DAM_VOLUME` | `INTEGER` | 100.0% | Dam Volume (cubic yards) (source field `DAM_VOLUME`). |
| `YEAR_COMPLETED` | `DOUBLE` | 11.9% | Year Completed (source field `YEAR_COMPLETED`). |
| `NID_STORAGE` | `BIGINT` | 0.0% | National Inventory of Dams (NID) Storage (source field `NID_STORAGE`). |
| `MAX_STORAGE` | `DOUBLE` | 0.0% | Maximum Storage (source field `MAX_STORAGE`). |
| `NORMAL_STORAGE` | `DOUBLE` | 0.0% | Normal Storage (acre feet) (source field `NORMAL_STORAGE`). |
| `SURFACE_AREA` | `DOUBLE` | 47.62% | Surface Area (acres) (source field `SURFACE_AREA`). |
| `DRAINAGE_AREA` | `DOUBLE` | 71.43% | Drainage Area (Square Miles) (source field `DRAINAGE_AREA`). |
| `MAX_DISCHARGE` | `DOUBLE` | 85.71% | Maximum Discharge (source field `MAX_DISCHARGE`). |
| `SPILLWAY_TYPE` | `VARCHAR` | 2.38% | Spillway Type (source field `SPILLWAY_TYPE`). |
| `SPILLWAY_WIDTH` | `DOUBLE` | 83.33% | Spillway Width (feet) (source field `SPILLWAY_WIDTH`). |
| `NUMBER_OF_LOCKS` | `DOUBLE` | 88.1% | Number of Locks (source field `NUMBER_OF_LOCKS`). |
| `LENGTH_OF_LOCKS` | `DOUBLE` | 88.1% | Length of Locks (feet) (source field `LENGTH_OF_LOCKS`). |
| `WIDTH_OF_LOCKS` | `DOUBLE` | 88.1% | Lock Width (feet) (source field `WIDTH_OF_LOCKS`). |
| `YEARS_MODIFIED` | `VARCHAR` | 95.24% | Year Modified (source field `YEARS_MODIFIED`). |
| `OUTLET_GATES` | `VARCHAR` | 0.0% | Outlet Gates (source field `OUTLET_GATES`). |
| `ASSOCIATED_STRUCTURES` | `INTEGER` | 100.0% | Number of Associated Structures (source field `ASSOCIATED_STRUCTURES`). |
| `LAST_INSPECTION_DATE` | `TIMESTAMP WITH TIME ZONE` | 21.43% | Last Inspection Date (source field `LAST_INSPECTION_DATE`). |
| `INSPECTION_FREQUENCY` | `DOUBLE` | 80.95% | Inspection Frequency (source field `INSPECTION_FREQUENCY`). |
| `HAZARD_POTENTIAL` | `VARCHAR` | 0.0% | Hazard Potential Classification (source field `HAZARD_POTENTIAL`). |
| `CONDITION_ASSESSMENT` | `VARCHAR` | 0.0% | Dam Condition Assessment (source field `CONDITION_ASSESSMENT`). |
| `CONDITION_ASSESS_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Recent Dam Assessment Date (source field `CONDITION_ASSESS_DATE`). |
| `EAP_PREPARED` | `INTEGER` | 100.0% | Emergency Action Plan (EAP) Prepared (source field `EAP_PREPARED`). |
| `EAP_LAST_REV_DATE` | `TIMESTAMP WITH TIME ZONE` | 95.24% | Emergency Action Plan (EAP) Last Reviewed Date (source field `EAP_LAST_REV_DATE`). |
| `SE_ANNO_CAD_DATA` | `VARCHAR` | 0.0% | Source attribute `SE_ANNO_CAD_DATA` (VARCHAR; publisher has not released a separate field definition). |
| `FORMER_NAMES` | `VARCHAR` | 88.1% | Former Names (source field `FORMER_NAMES`). |
| `IS_ASSOCIATED_STRUCTURE` | `VARCHAR` | 0.0% | Is Associated Structure? (source field `IS_ASSOCIATED_STRUCTURE`). |
| `AIANNH` | `INTEGER` | 100.0% | American Indian/Alaska Native/Native Hawaiian (source field `AIANNH`). |
| `FEDERALLY_REGULATED_DAM` | `VARCHAR` | 0.0% | Federally Regulated Dam (source field `FEDERALLY_REGULATED_DAM`). |
| `BUILT_UNDER_SEC_OF_AG_AUTH` | `VARCHAR` | 0.0% | Built Under the Authority of the Secretary of Agriculture (source field `BUILT_UNDER_SEC_OF_AG_AUTH`). |
| `NRCS_WATERSHED_DAM_AUTH` | `VARCHAR` | 0.0% | Natural Resources Conservation Service (NRCS) Watershed Dam Authorization (source field `NRCS_WATERSHED_DAM_AUTH`). |
| `OPERATIONAL_STATUS` | `VARCHAR` | 11.9% | Operational Status (source field `OPERATIONAL_STATUS`). |
| `OPERATIONAL_STATUS_DATE` | `TIMESTAMP WITH TIME ZONE` | 11.9% | Operational Status Date (source field `OPERATIONAL_STATUS_DATE`). |
| `WEBSITE_URL` | `VARCHAR` | 0.0% | Website URL (source field `WEBSITE_URL`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers (USACE NID)
- **Upstream source:** [https://nid.sec.usace.army.mil/](https://nid.sec.usace.army.mil/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 42
- **PMTiles zoom range:** z8–z8
- **Privacy redactions:** Stripped upstream PII fields: `OTHER_NAMES`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
