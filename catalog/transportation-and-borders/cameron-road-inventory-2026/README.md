# Cameron County Maintained Road Inventory (2026)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cameron-road-inventory-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

3,119 county-maintained rural/unincorporated road inventory segments (updated July 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-road-inventory-2026/cameron-road-inventory-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `SURFACE` | `VARCHAR` | 0.0% | Source attribute `SURFACE` (VARCHAR; publisher has not released a separate field definition). |
| `PREFIX` | `VARCHAR` | 97.15% | Source attribute `PREFIX` (VARCHAR; publisher has not released a separate field definition). |
| `ST_NAME` | `VARCHAR` | 0.0% | Source attribute `ST_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `ST_TYPE` | `VARCHAR` | 12.28% | Source attribute `ST_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `SUFFIX` | `VARCHAR` | 96.7% | Source attribute `SUFFIX` (VARCHAR; publisher has not released a separate field definition). |
| `CODE` | `BIGINT` | 0.0% | Source attribute `CODE` (BIGINT; publisher has not released a separate field definition). |
| `SEG_LEN_MI` | `DOUBLE` | 0.0% | Source attribute `SEG_LEN_MI` (DOUBLE; publisher has not released a separate field definition). |
| `SEG_LEN_FT` | `DOUBLE` | 0.0% | Source attribute `SEG_LEN_FT` (DOUBLE; publisher has not released a separate field definition). |
| `COMM_PCT` | `VARCHAR` | 0.0% | Source attribute `COMM_PCT` (VARCHAR; publisher has not released a separate field definition). |
| `NOTES` | `VARCHAR` | 90.32% | Source attribute `NOTES` (VARCHAR; publisher has not released a separate field definition). |
| `No_Lanes` | `DOUBLE` | 0.03% | Source attribute `No_Lanes` (DOUBLE; publisher has not released a separate field definition). |
| `Design` | `DOUBLE` | 0.1% | Source attribute `Design` (DOUBLE; publisher has not released a separate field definition). |
| `Proposed` | `DOUBLE` | 1.41% | Source attribute `Proposed` (DOUBLE; publisher has not released a separate field definition). |
| `STREET` | `VARCHAR` | 0.0% | Source attribute `STREET` (VARCHAR; publisher has not released a separate field definition). |
| `SUBDIVISIO` | `VARCHAR` | 97.92% | Source attribute `SUBDIVISIO` (VARCHAR; publisher has not released a separate field definition). |
| `PAGE` | `VARCHAR` | 95.45% | Source attribute `PAGE` (VARCHAR; publisher has not released a separate field definition). |
| `RIGHT_OF_W` | `VARCHAR` | 98.01% | Source attribute `RIGHT_OF_W` (VARCHAR; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 1.19% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Le_1` | `DOUBLE` | 1.19% | Source attribute `Shape_Le_1` (DOUBLE; publisher has not released a separate field definition). |
| `STREE_VIEW` | `VARCHAR` | 0.0% | Source attribute `STREE_VIEW` (VARCHAR; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/COUNTY_ROAD_INVENTORY_2026/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/COUNTY_ROAD_INVENTORY_2026/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `3,119`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
