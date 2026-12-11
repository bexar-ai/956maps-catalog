# Cameron County Commissioner Precincts

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-commissioner-precincts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

4 County Commissioner precinct polygons with 2020 population, VAP, acreage, and official names.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-commissioner-precincts/cameron-commissioner-precincts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `CC_CommPct` | `VARCHAR` | 0.0% | Source attribute `CC_CommPct` (VARCHAR; publisher has not released a separate field definition). |
| `COMM_PCT` | `VARCHAR` | 0.0% | Source attribute `COMM_PCT` (VARCHAR; publisher has not released a separate field definition). |
| `TITLE` | `VARCHAR` | 0.0% | Source attribute `TITLE` (VARCHAR; publisher has not released a separate field definition). |
| `COMM_NAME` | `VARCHAR` | 0.0% | Source attribute `COMM_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `TOTAL_POP_` | `BIGINT` | 0.0% | Source attribute `TOTAL_POP_` (BIGINT; publisher has not released a separate field definition). |
| `Elec_Pop_2` | `BIGINT` | 0.0% | Source attribute `Elec_Pop_2` (BIGINT; publisher has not released a separate field definition). |
| `TOTAL_VAP_` | `BIGINT` | 0.0% | Source attribute `TOTAL_VAP_` (BIGINT; publisher has not released a separate field definition). |
| `Elec_VAP_P` | `BIGINT` | 0.0% | Source attribute `Elec_VAP_P` (BIGINT; publisher has not released a separate field definition). |
| `COMM_WebLi` | `VARCHAR` | 0.0% | Source attribute `COMM_WebLi` (VARCHAR; publisher has not released a separate field definition). |
| `VoterCode` | `VARCHAR` | 0.0% | Source attribute `VoterCode` (VARCHAR; publisher has not released a separate field definition). |
| `Acres` | `BIGINT` | 0.0% | Source attribute `Acres` (BIGINT; publisher has not released a separate field definition). |
| `SqMi` | `BIGINT` | 0.0% | Source attribute `SqMi` (BIGINT; publisher has not released a separate field definition). |
| `CommPctLin` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CommPctLin` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `CommPctsLi` | `VARCHAR` | 0.0% | Source attribute `CommPctsLi` (VARCHAR; publisher has not released a separate field definition). |
| `DrawnBy` | `VARCHAR` | 0.0% | Source attribute `DrawnBy` (VARCHAR; publisher has not released a separate field definition). |
| `ModifiedDa` | `VARCHAR` | 0.0% | Source attribute `ModifiedDa` (VARCHAR; publisher has not released a separate field definition). |
| `Shape_STAr` | `DOUBLE` | 0.0% | Source attribute `Shape_STAr` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_STLe` | `DOUBLE` | 0.0% | Source attribute `Shape_STLe` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT / Elections GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/CC_CommPcts_2022_/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/CC_CommPcts_2022_/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `4`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
