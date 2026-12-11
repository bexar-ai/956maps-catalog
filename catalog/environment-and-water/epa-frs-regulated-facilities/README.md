# EPA FRS All Regulated Facilities — Air, NPDES, TRI, RCRA, Superfund & Brownfields (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/epa-frs-regulated-facilities/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Complete U.S. EPA Facility Registry Service (FRS) regulated environmental facility interests in Cameron County (`COUNTY_NAME='CAMERON'`), spanning NPDES wastewater permits, ICIS-AIR industrial air permits, AIR_AQS air monitors, RCRA hazardous waste handlers, Toxics Release Inventory (TRI) facilities, SEMS Superfund sites, and ACRES Brownfields.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-frs-regulated-facilities/epa-frs-regulated-facilities.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `REGISTRY_ID` | `VARCHAR` | 0.0% | EPA Facility Registry Service unique 12-digit facility identifier. |
| `PRIMARY_NAME` | `VARCHAR` | 0.2% | Source attribute `PRIMARY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `LOCATION_ADDRESS` | `VARCHAR` | 0.48% | Source attribute `LOCATION_ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `CITY_NAME` | `VARCHAR` | 0.62% | Source attribute `CITY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY_NAME` | `VARCHAR` | 0.0% | Source attribute `COUNTY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `FIPS_CODE` | `VARCHAR` | 4.1% | Source attribute `FIPS_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_CODE` | `VARCHAR` | 0.0% | Source attribute `STATE_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `POSTAL_CODE` | `VARCHAR` | 0.51% | Source attribute `POSTAL_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE83` | `DOUBLE` | 0.0% | Source attribute `LATITUDE83` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE83` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE83` (DOUBLE; publisher has not released a separate field definition). |
| `HUC8_CODE` | `VARCHAR` | 0.0% | Source attribute `HUC8_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `ACCURACY_VALUE` | `DOUBLE` | 30.81% | Source attribute `ACCURACY_VALUE` (DOUBLE; publisher has not released a separate field definition). |
| `COLLECT_MTH_DESC` | `VARCHAR` | 25.45% | Source attribute `COLLECT_MTH_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `REF_POINT_DESC` | `VARCHAR` | 26.07% | Source attribute `REF_POINT_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `CREATE_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CREATE_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `UPDATE_DATE` | `TIMESTAMP WITH TIME ZONE` | 78.2% | Source attribute `UPDATE_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `LAST_REPORTED_DATE` | `TIMESTAMP WITH TIME ZONE` | 62.5% | Source attribute `LAST_REPORTED_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `FAC_URL` | `VARCHAR` | 0.0% | Source attribute `FAC_URL` (VARCHAR; publisher has not released a separate field definition). |
| `PGM_SYS_ID` | `VARCHAR` | 0.0% | Source attribute `PGM_SYS_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PGM_SYS_ACRNM` | `VARCHAR` | 0.0% | EPA regulatory program acronym (`NPDES`, `AIRS`, `RCRAINFO`, `TRIS`, `SEMS`, `ACRES`, `TX-TCEQ ACR`, etc.). |
| `INTEREST_TYPE` | `VARCHAR` | 0.0% | Specific regulatory interest role at the facility. |
| `ACTIVE_STATUS` | `VARCHAR` | 50.42% | Source attribute `ACTIVE_STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `PROGRAM_URL` | `VARCHAR` | 97.22% | Source attribute `PROGRAM_URL` (VARCHAR; publisher has not released a separate field definition). |
| `PGM_REPORT_URL` | `VARCHAR` | 0.0% | Source attribute `PGM_REPORT_URL` (VARCHAR; publisher has not released a separate field definition). |
| `PUBLIC_IND` | `VARCHAR` | 0.0% | Source attribute `PUBLIC_IND` (VARCHAR; publisher has not released a separate field definition). |
| `FEDERAL_AGENCY_NAME` | `INTEGER` | 100.0% | Federal Agency Name (source field `FEDERAL_AGENCY_NAME`). |
| `HUC_12` | `INTEGER` | 100.0% | Hydrologic Unit Code (HUC) 12-digit (source field `HUC_12`). |
| `FEDERAL_LAND_IND` | `VARCHAR` | 99.94% | Federal Land Indicator (source field `FEDERAL_LAND_IND`). |
| `FED_FACILITY_CODE` | `VARCHAR` | 68.34% | Federal Facility Code (source field `FED_FACILITY_CODE`). |
| `EPA_REGION_CODE` | `VARCHAR` | 4.1% | EPA Region Code (source field `EPA_REGION_CODE`). |
| `KEY_FIELD` | `VARCHAR` | 0.0% | Key Field (source field `KEY_FIELD`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Environmental Protection Agency (EPA OEI FRS)
- **Upstream source:** [https://geodata.epa.gov/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/8](https://geodata.epa.gov/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/8)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `3,560`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
