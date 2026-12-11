# Cameron County Irrigation Districts

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/cameron-irrigation-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

13 statutory Cameron County Irrigation District polygons with acreage and district info (layer 7).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-irrigation-districts/cameron-irrigation-districts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Irrigation` | `VARCHAR` | 0.0% | Source attribute `Irrigation` (VARCHAR; publisher has not released a separate field definition). |
| `District_N` | `VARCHAR` | 7.69% | Source attribute `District_N` (VARCHAR; publisher has not released a separate field definition). |
| `Acreage` | `BIGINT` | 0.0% | Source attribute `Acreage` (BIGINT; publisher has not released a separate field definition). |
| `notes` | `VARCHAR` | 0.0% | Source attribute `notes` (VARCHAR; publisher has not released a separate field definition). |
| `Acreage_2` | `DOUBLE` | 0.0% | Source attribute `Acreage_2` (DOUBLE; publisher has not released a separate field definition). |
| `WEBSITE` | `VARCHAR` | 7.69% | Source attribute `WEBSITE` (VARCHAR; publisher has not released a separate field definition). |
| `ADDRESS` | `VARCHAR` | 7.69% | Source attribute `ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICTID` | `VARCHAR` | 23.08% | DISTRICT ID (source field `DISTRICTID`). |
| `COMMENTS` | `VARCHAR` | 76.92% | Source attribute `COMMENTS` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/IRRIGATION_DISTRICTS_CAMERON/FeatureServer/7](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/IRRIGATION_DISTRICTS_CAMERON/FeatureServer/7)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `13`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
