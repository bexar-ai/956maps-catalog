# Cameron County Sewer Utility CCN Service Areas

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/cameron-ccn-sewer/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

21 wastewater/sewer utility CCN polygons (19 intersecting Cameron County, layer 5).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccn-sewer/cameron-ccn-sewer.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `TYPE` | `BIGINT` | 0.0% | Source attribute `TYPE` (BIGINT; publisher has not released a separate field definition). |
| `CCN_NO` | `VARCHAR` | 0.0% | Source attribute `CCN_NO` (VARCHAR; publisher has not released a separate field definition). |
| `UTILITY` | `VARCHAR` | 0.0% | Source attribute `UTILITY` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 0.0% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `CCN_TYPE` | `VARCHAR` | 0.0% | Source attribute `CCN_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `ADDRESS` | `VARCHAR` | 21.05% | Source attribute `ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `WEBSITE` | `VARCHAR` | 26.32% | Source attribute `WEBSITE` (VARCHAR; publisher has not released a separate field definition). |
| `LOCATION_PLANT` | `VARCHAR` | 21.05% | LOCATION PLANT (source field `LOCATION_PLANT`). |
| `OTHER` | `INTEGER` | 100.0% | Source attribute `OTHER` (INTEGER; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT / PUC Texas
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/CCN_SEWER_GCS_CAMERON_view/FeatureServer/5](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/CCN_SEWER_GCS_CAMERON_view/FeatureServer/5)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `19`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
