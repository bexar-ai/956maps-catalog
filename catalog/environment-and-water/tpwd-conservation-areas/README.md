# TPWD Conservation Opportunity Areas (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tpwd-conservation-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Conservation Action Plan (TCAP) Conservation Opportunity Area priority polygons clipped to Cameron County, identifying priority Tamaulipan brushland, coastal prairie, estuarine, and migratory bird corridors.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-conservation-areas/tpwd-conservation-areas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Veg_ID` | `BIGINT` | 0.0% | Source attribute `Veg_ID` (BIGINT; publisher has not released a separate field definition). |
| `Descriptive_Landcover` | `VARCHAR` | 0.0% | Source attribute `Descriptive_Landcover` (VARCHAR; publisher has not released a separate field definition). |
| `Habitat_Name` | `VARCHAR` | 0.0% | Source attribute `Habitat_Name` (VARCHAR; publisher has not released a separate field definition). |
| `HUC12` | `VARCHAR` | 0.0% | Source attribute `HUC12` (VARCHAR; publisher has not released a separate field definition). |
| `Restoration_Intensity` | `VARCHAR` | 0.0% | Source attribute `Restoration_Intensity` (VARCHAR; publisher has not released a separate field definition). |
| `Fragmentation_Level` | `VARCHAR` | 0.0% | Source attribute `Fragmentation_Level` (VARCHAR; publisher has not released a separate field definition). |
| `COA_Category` | `VARCHAR` | 0.0% | Source attribute `COA_Category` (VARCHAR; publisher has not released a separate field definition). |
| `Acres` | `DOUBLE` | 0.0% | Source attribute `Acres` (DOUBLE; publisher has not released a separate field definition). |
| `Observed_Species` | `VARCHAR` | 0.0% | Source attribute `Observed_Species` (VARCHAR; publisher has not released a separate field definition). |
| `Range_Expected_Species` | `VARCHAR` | 0.0% | Source attribute `Range_Expected_Species` (VARCHAR; publisher has not released a separate field definition). |
| `Model_Version` | `VARCHAR` | 0.0% | Source attribute `Model_Version` (VARCHAR; publisher has not released a separate field definition). |
| `Shape_Length` | `DOUBLE` | 0.0% | Source attribute `Shape_Length` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Area` | `DOUBLE` | 0.0% | Source attribute `Shape_Area` (DOUBLE; publisher has not released a separate field definition). |
| `SWAP_System` | `VARCHAR` | 0.0% | Source attribute `SWAP_System` (VARCHAR; publisher has not released a separate field definition). |
| `Ecological_Score` | `DOUBLE` | 0.0% | Source attribute `Ecological_Score` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Parks & Wildlife Department (TPWD)
- **Upstream source:** [https://tpwd.texas.gov/gis/](https://tpwd.texas.gov/gis/)
- **License:** `other` ([Terms of Use](https://tpwd.texas.gov/gis/))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 394
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
