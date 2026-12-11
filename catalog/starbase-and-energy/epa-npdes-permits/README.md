# EPA FRS NPDES Wastewater Permits & Outfalls — Starbase, SpaceX, LNG & Port of Brownsville

**[Open in data browser](https://956maps.com/#/starbase-and-energy/epa-npdes-permits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. EPA Facility Registry Service (FRS) National Pollutant Discharge Elimination System (NPDES) permits and industrial/stormwater discharge sites in Cameron County (`COUNTY_NAME='CAMERON'`). Directly geocodes `STARBASE - PAD 2` (`TXR05GD61`), `STARBASE LAUNCH PAD SITE` (`TXR1554TU`), `SPACEX - HUDDLESTON SITE` (`TXR1532XZ`), Valero Brownsville Terminal, and Port of Brownsville industrial facilities.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/epa-npdes-permits/epa-npdes-permits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | FID (source field `OBJECTID`). |
| `REGISTRY_ID` | `VARCHAR` | 0.0% | Source attribute `REGISTRY_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PRIMARY_NAME` | `VARCHAR` | 0.0% | Source attribute `PRIMARY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `LOCATION_ADDRESS` | `VARCHAR` | 0.0% | Source attribute `LOCATION_ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `CITY_NAME` | `VARCHAR` | 0.85% | Source attribute `CITY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY_NAME` | `VARCHAR` | 0.0% | Source attribute `COUNTY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `FIPS_CODE` | `VARCHAR` | 0.0% | Source attribute `FIPS_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_CODE` | `VARCHAR` | 0.0% | Source attribute `STATE_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `POSTAL_CODE` | `VARCHAR` | 0.85% | Source attribute `POSTAL_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE83` | `DOUBLE` | 0.0% | Source attribute `LATITUDE83` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE83` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE83` (DOUBLE; publisher has not released a separate field definition). |
| `HUC8_CODE` | `VARCHAR` | 0.0% | Source attribute `HUC8_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `ACCURACY_VALUE` | `DOUBLE` | 60.77% | Source attribute `ACCURACY_VALUE` (DOUBLE; publisher has not released a separate field definition). |
| `COLLECT_MTH_DESC` | `VARCHAR` | 59.7% | Source attribute `COLLECT_MTH_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `REF_POINT_DESC` | `VARCHAR` | 60.02% | Source attribute `REF_POINT_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `CREATE_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CREATE_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `UPDATE_DATE` | `TIMESTAMP WITH TIME ZONE` | 86.78% | Source attribute `UPDATE_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `LAST_REPORTED_DATE` | `TIMESTAMP WITH TIME ZONE` | 8.74% | lAST_REPORTED_DATE (source field `LAST_REPORTED_DATE`). |
| `FAC_URL` | `VARCHAR` | 0.0% | Source attribute `FAC_URL` (VARCHAR; publisher has not released a separate field definition). |
| `PGM_SYS_ID` | `VARCHAR` | 0.0% | Source attribute `PGM_SYS_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PGM_SYS_ACRNM` | `VARCHAR` | 0.0% | Source attribute `PGM_SYS_ACRNM` (VARCHAR; publisher has not released a separate field definition). |
| `INTEREST_TYPE` | `VARCHAR` | 0.0% | Source attribute `INTEREST_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `PROGRAM_URL` | `VARCHAR` | 98.4% | Source attribute `PROGRAM_URL` (VARCHAR; publisher has not released a separate field definition). |
| `PUBLIC_IND` | `VARCHAR` | 0.0% | Source attribute `PUBLIC_IND` (VARCHAR; publisher has not released a separate field definition). |
| `ACTIVE_STATUS` | `VARCHAR` | 3.2% | Source attribute `ACTIVE_STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `PGM_REPORT_URL` | `VARCHAR` | 0.0% | Source attribute `PGM_REPORT_URL` (VARCHAR; publisher has not released a separate field definition). |
| `FEDERAL_AGENCY_NAME` | `DOUBLE` | 100.0% | Federal Agency Name (source field `FEDERAL_AGENCY_NAME`). |
| `HUC_12` | `DOUBLE` | 100.0% | Hydrologic Unit Code (HUC) 12-digit (source field `HUC_12`). |
| `FEDERAL_LAND_IND` | `DOUBLE` | 100.0% | Federal Land Indicator (source field `FEDERAL_LAND_IND`). |
| `FED_FACILITY_CODE` | `VARCHAR` | 63.86% | Federal Facility Code (source field `FED_FACILITY_CODE`). |
| `EPA_REGION_CODE` | `VARCHAR` | 0.0% | EPA Region Code (source field `EPA_REGION_CODE`). |
| `KEY_FIELD` | `VARCHAR` | 0.0% | Key Field (source field `KEY_FIELD`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Mixed 5-digit, 9-digit, and hyphenated ZIP+4 values in `POSTAL_CODE` were normalized to clean 5-character ZIP strings (with `'00000'` placeholders mapped to `NULL`).

## License & Provenance

- **Producer:** U.S. Environmental Protection Agency (EPA OEI FRS)
- **Upstream source:** [https://geodata.epa.gov/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/11](https://geodata.epa.gov/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/11)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `938`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
