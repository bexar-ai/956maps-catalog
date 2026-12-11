# Cameron County Thoroughfare Plan

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cameron-thoroughfare-plan/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

2,809 adopted Cameron County Thoroughfare Plan corridor segments (approved Feb 2024).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-thoroughfare-plan/cameron-thoroughfare-plan.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | FID (source field `OBJECTID`). |
| `NAME` | `VARCHAR` | 99.74% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `UPDTHF` | `VARCHAR` | 99.74% | Source attribute `UPDTHF` (VARCHAR; publisher has not released a separate field definition). |
| `RoadType` | `VARCHAR` | 99.74% | Source attribute `RoadType` (VARCHAR; publisher has not released a separate field definition). |
| `RdClass` | `VARCHAR` | 99.74% | Source attribute `RdClass` (VARCHAR; publisher has not released a separate field definition). |
| `Fin_Cat` | `VARCHAR` | 0.11% | Source attribute `Fin_Cat` (VARCHAR; publisher has not released a separate field definition). |
| `Year` | `BIGINT` | 0.0% | Source attribute `Year` (BIGINT; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `ROW` | `VARCHAR` | 0.0% | Source attribute `ROW` (VARCHAR; publisher has not released a separate field definition). |
| `NOTES` | `VARCHAR` | 96.67% | Source attribute `NOTES` (VARCHAR; publisher has not released a separate field definition). |
| `Fin_Cat_1` | `VARCHAR` | 99.74% | Source attribute `Fin_Cat_1` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Deduplicated exact duplicate segments, converted blank whitespace strings to `NULL`, and dropped 13 completely blank upstream columns (`NAME` remains blank on most segments upstream).

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/C_2023_Thoroughfare_Approved_February_2024/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/C_2023_Thoroughfare_Approved_February_2024/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `2,672`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
