# RGVMPO Regional Thoroughfare Plan (2024)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-thoroughfare-plan/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Rio Grande Valley Metropolitan Planning Organization (RGVMPO) Metropolitan Thoroughfare Plan roadway corridor segments clipped to Cameron County, Texas (2,390 deduplicated corridor segments with functional classification and planned right-of-way attributes).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-thoroughfare-plan/rgvmpo-thoroughfare-plan.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Fin_Cat` | `VARCHAR` | 0.0% | Source attribute `Fin_Cat` (VARCHAR; publisher has not released a separate field definition). |
| `Year` | `BIGINT` | 0.0% | Source attribute `Year` (BIGINT; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `ROW` | `VARCHAR` | 0.0% | Source attribute `ROW` (VARCHAR; publisher has not released a separate field definition). |
| `NOTES` | `VARCHAR` | 96.36% | Source attribute `NOTES` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Len` | `DOUBLE` | 0.0% | Source attribute `Shape__Len` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Clipped strictly to the Cameron County boundary (removing 446 out-of-county Hidalgo/Willacy segments), deduplicated exact duplicate segments, converted blank whitespace strings to `NULL`, and dropped 13 completely blank upstream columns.

## License & Provenance

- **Producer:** Rio Grande Valley Metropolitan Planning Organization
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Thoroughfare_Plan_2024_10242024/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Thoroughfare_Plan_2024_10242024/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `2,390`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
