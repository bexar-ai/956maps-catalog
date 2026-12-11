# RGVMPO Cameron County Bicycle Crashes

**[Open in data browser](https://956maps.com/#/safety-and-emergency/rgvmpo-cameron-bike-crashes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

229 geocoded bicycle crash records in Cameron County (published Feb 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-cameron-bike-crashes/rgvmpo-cameron-bike-crashes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Year` | `BIGINT` | 0.0% | Source attribute `Crash_Year` (BIGINT; publisher has not released a separate field definition). |
| `Crash_ID` | `BIGINT` | 0.0% | Source attribute `Crash_ID` (BIGINT; publisher has not released a separate field definition). |
| `City` | `VARCHAR` | 0.0% | Source attribute `City` (VARCHAR; publisher has not released a separate field definition). |
| `Crash_Lati` | `DOUBLE` | 0.0% | Source attribute `Crash_Lati` (DOUBLE; publisher has not released a separate field definition). |
| `Crash_Long` | `DOUBLE` | 0.0% | Source attribute `Crash_Long` (DOUBLE; publisher has not released a separate field definition). |
| `Fatal_Cras` | `BIGINT` | 0.0% | Source attribute `Fatal_Cras` (BIGINT; publisher has not released a separate field definition). |
| `Suspected_` | `BIGINT` | 0.0% | Source attribute `Suspected_` (BIGINT; publisher has not released a separate field definition). |
| `Suspected1` | `BIGINT` | 0.0% | Source attribute `Suspected1` (BIGINT; publisher has not released a separate field definition). |
| `Possible_I` | `BIGINT` | 0.0% | Source attribute `Possible_I` (BIGINT; publisher has not released a separate field definition). |
| `Non_Injury` | `BIGINT` | 0.0% | Source attribute `Non_Injury` (BIGINT; publisher has not released a separate field definition). |
| `Unknown_In` | `BIGINT` | 0.0% | Source attribute `Unknown_In` (BIGINT; publisher has not released a separate field definition). |
| `Total_Cras` | `BIGINT` | 0.0% | Source attribute `Total_Cras` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / TxDOT CRIS
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Cameron_County_Bicycle_Crashes/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Cameron_County_Bicycle_Crashes/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `229`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
