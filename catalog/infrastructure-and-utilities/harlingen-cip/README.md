# City of Harlingen Capital Improvement Projects (CIP)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/harlingen-cip/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

170 capital improvement project polygons with department, category, phase, and progress fields.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-cip/harlingen-cip.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DISPLAY` | `VARCHAR` | 1.76% | Source attribute `DISPLAY` (VARCHAR; publisher has not released a separate field definition). |
| `COMPLETED` | `VARCHAR` | 2.35% | Source attribute `COMPLETED` (VARCHAR; publisher has not released a separate field definition). |
| `STORYMAP` | `VARCHAR` | 59.41% | Source attribute `STORYMAP` (VARCHAR; publisher has not released a separate field definition). |
| `ASSIGN` | `VARCHAR` | 77.65% | Source attribute `ASSIGN` (VARCHAR; publisher has not released a separate field definition). |
| `REPORT` | `VARCHAR` | 77.65% | Source attribute `REPORT` (VARCHAR; publisher has not released a separate field definition). |
| `PCOUNT` | `BIGINT` | 0.0% | Source attribute `PCOUNT` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `VARCHAR` | 67.65% | Source attribute `ID` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 1.18% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `DEPARTMENT` | `VARCHAR` | 1.18% | Source attribute `DEPARTMENT` (VARCHAR; publisher has not released a separate field definition). |
| `CATEGORY` | `VARCHAR` | 1.18% | Source attribute `CATEGORY` (VARCHAR; publisher has not released a separate field definition). |
| `CATEGORY_ICON` | `VARCHAR` | 47.65% | CATEGORY ICON (source field `CATEGORY_ICON`). |
| `SUBCATEGORY` | `VARCHAR` | 47.06% | SUB-CATEGORY (source field `SUBCATEGORY`). |
| `PHASE` | `VARCHAR` | 18.24% | Source attribute `PHASE` (VARCHAR; publisher has not released a separate field definition). |
| `DESCRIPTION` | `VARCHAR` | 25.29% | Source attribute `DESCRIPTION` (VARCHAR; publisher has not released a separate field definition). |
| `NTP` | `TIMESTAMP WITH TIME ZONE` | 98.24% | Source attribute `NTP` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `CONTRACT_TIME` | `DOUBLE` | 98.82% | CONTRACT DAYS (source field `CONTRACT_TIME`). |
| `PLANNING_PROGRESS` | `BIGINT` | 0.0% | Source attribute `PLANNING_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `PRO_SERVICES_PROGRESS` | `BIGINT` | 0.0% | Source attribute `PRO_SERVICES_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `SCHEMATIC_DESIGN_PROGRESS` | `BIGINT` | 0.0% | Source attribute `SCHEMATIC_DESIGN_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `ACQUISITION_PROGRESS` | `BIGINT` | 0.0% | Source attribute `ACQUISITION_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `PLANS30_PROGRESS` | `BIGINT` | 0.0% | Source attribute `PLANS30_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `PLANS60_PROGRESS` | `BIGINT` | 0.0% | Source attribute `PLANS60_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `PLANS90_PROGRESS` | `BIGINT` | 0.0% | Source attribute `PLANS90_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `PLANS100_PROGRESS` | `BIGINT` | 0.0% | Source attribute `PLANS100_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `BID_PROGRESS` | `BIGINT` | 0.0% | Source attribute `BID_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `CITY_COUNCIL_PROGRESS` | `BIGINT` | 0.0% | Source attribute `CITY_COUNCIL_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `CONSTRUCTION_PROGRESS` | `BIGINT` | 0.0% | Source attribute `CONSTRUCTION_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `SUBSTANTIAL_PROGRESS` | `BIGINT` | 0.0% | Source attribute `SUBSTANTIAL_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `COMPLETED_PROGRESS` | `BIGINT` | 0.0% | Source attribute `COMPLETED_PROGRESS` (BIGINT; publisher has not released a separate field definition). |
| `COMPLETED_END` | `TIMESTAMP WITH TIME ZONE` | 88.24% | Source attribute `COMPLETED_END` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `ACCOUNT_NUMBER` | `VARCHAR` | 81.18% | ACCOUNT NUMBER (source field `ACCOUNT_NUMBER`). |
| `ACCOUNT_NAME` | `VARCHAR` | 62.35% | ACCOUNT NAME (source field `ACCOUNT_NAME`). |
| `TOTAL_BUDGET` | `DOUBLE` | 99.41% | TOTAL BUDGET (source field `TOTAL_BUDGET`). |
| `PROJECT_ACTUAL_COST` | `DOUBLE` | 31.18% | PROJECT ACTUAL COST (source field `PROJECT_ACTUAL_COST`). |
| `PROJECT_PAID_TO_DATE` | `DOUBLE` | 31.76% | PROJECT PAID-TO-DATE (source field `PROJECT_PAID_TO_DATE`). |
| `PROJECT_BALANCE` | `DOUBLE` | 0.59% | PROJECT BALANCE (source field `PROJECT_BALANCE`). |
| `CURRENT_STATUS` | `VARCHAR` | 8.82% | CURRENT STATUS (source field `CURRENT_STATUS`). |
| `PRIOR_STATUS` | `VARCHAR` | 80.59% | PRIOR STATUS (source field `PRIOR_STATUS`). |
| `STATUS01` | `VARCHAR` | 95.29% | STATUS 1 (source field `STATUS01`). |
| `STATUS02` | `VARCHAR` | 95.88% | STATUS 2 (source field `STATUS02`). |
| `STATUS03` | `VARCHAR` | 97.06% | STATUS 3 (source field `STATUS03`). |
| `STATUS04` | `VARCHAR` | 97.65% | STATUS 4 (source field `STATUS04`). |
| `STATUS05` | `VARCHAR` | 98.82% | STATUS 5 (source field `STATUS05`). |
| `STATUS06` | `VARCHAR` | 98.82% | STATUS 6 (source field `STATUS06`). |
| `PW_PAVING_MILES` | `BIGINT` | 0.0% | Source attribute `PW_PAVING_MILES` (BIGINT; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | SHAPE__Area (source field `Shape__Area`). |
| `Shape__Length` | `DOUBLE` | 0.0% | SHAPE__Length (source field `Shape__Length`). |
| `OVERALL_PROGRESS` | `DOUBLE` | 47.65% | OVERALL PROGRESS (source field `OVERALL_PROGRESS`). |
| `DISTRICT` | `VARCHAR` | 81.76% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate_1` | `TIMESTAMP WITH TIME ZONE` | 0.0% | CreationDate (source field `CreationDate_1`). |
| `EditDate_1` | `TIMESTAMP WITH TIME ZONE` | 0.0% | EditDate (source field `EditDate_1`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- 306 completely unpopulated upstream budget/delay/phase schema columns and internal staff username columns (`Creator`/`Editor`/`Creator_1`/`Editor_1`) were dropped.
- Upstream `COMPLETED_END` dates extend into future planning horizons (through `2027-12-21`), mixing planned completion targets with completed project dates; 13 `*_PROGRESS` fields are constant `0` upstream.

## License & Provenance

- **Producer:** City of Harlingen Engineering / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HARLINGEN_CAPITAL_IMPROVEMENT_PROJECTS/FeatureServer/1](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HARLINGEN_CAPITAL_IMPROVEMENT_PROJECTS/FeatureServer/1)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 170
- **PMTiles zoom range:** z8–z11

- **Privacy redactions:** Stripped upstream PII/account fields: `EIT`, `INSPECTOR`, `PM`, `PM_CONTACT`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
