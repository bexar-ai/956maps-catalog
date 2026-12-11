# Cameron County Isla Blanca Park Facilities

**[Open in data browser](https://956maps.com/#/environment-and-water/cameron-isla-blanca-park/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

14 point locations for Isla Blanca Park coastal amenities/facilities at the southern tip of South Padre Island.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cameron-isla-blanca-park/cameron-isla-blanca-park.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `NUM` | `DOUBLE` | 78.57% | Source attribute `NUM` (DOUBLE; publisher has not released a separate field definition). |
| `CORX` | `VARCHAR` | 92.86% | Source attribute `CORX` (VARCHAR; publisher has not released a separate field definition). |
| `CORY` | `VARCHAR` | 92.86% | Source attribute `CORY` (VARCHAR; publisher has not released a separate field definition). |
| `IMAGE` | `VARCHAR` | 92.86% | Source attribute `IMAGE` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County Parks / CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/ISLA_1/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/ISLA_1/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `14`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
