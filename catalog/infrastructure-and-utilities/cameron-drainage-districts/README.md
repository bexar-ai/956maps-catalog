# Cameron County Drainage Districts

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/cameron-drainage-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

5 statutory Cameron County Drainage District polygons (CCDD #1, #3, #4, #5, #6) with acreage and website metadata (layer 1).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-drainage-districts/cameron-drainage-districts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Drain_Dist` | `VARCHAR` | 0.0% | Source attribute `Drain_Dist` (VARCHAR; publisher has not released a separate field definition). |
| `District_N` | `BIGINT` | 0.0% | Source attribute `District_N` (BIGINT; publisher has not released a separate field definition). |
| `Acreage` | `BIGINT` | 0.0% | Source attribute `Acreage` (BIGINT; publisher has not released a separate field definition). |
| `Notes` | `INTEGER` | 100.0% | Source attribute `Notes` (VARCHAR; publisher has not released a separate field definition). |
| `Acreage_2` | `DOUBLE` | 0.0% | Source attribute `Acreage_2` (DOUBLE; publisher has not released a separate field definition). |
| `WEBSITE` | `VARCHAR` | 0.0% | Source attribute `WEBSITE` (VARCHAR; publisher has not released a separate field definition). |
| `OTHER` | `VARCHAR` | 20.0% | Source attribute `OTHER` (VARCHAR; publisher has not released a separate field definition). |
| `ADDRESS` | `VARCHAR` | 0.0% | Source attribute `ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `ENG_PERMITS` | `VARCHAR` | 60.0% | Source attribute `ENG_PERMITS` (VARCHAR; publisher has not released a separate field definition). |
| `WEBSITE_INFO` | `DOUBLE` | 100.0% | WEBSITE INFO (source field `WEBSITE_INFO`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/DRAINAGE_DISTRICTS_CAMERON/FeatureServer/1](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/DRAINAGE_DISTRICTS_CAMERON/FeatureServer/1)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `5`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
