# Brownsville Metro (BMetro) Bus Routes

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cob-bmetro-routes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

12 active BMetro fixed-route transit lines (updated Sept 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-bmetro-routes/cob-bmetro-routes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `shape_id` | `VARCHAR` | 0.0% | Source attribute `shape_id` (VARCHAR; publisher has not released a separate field definition). |
| `route_id` | `VARCHAR` | 0.0% | Source attribute `route_id` (VARCHAR; publisher has not released a separate field definition). |
| `agency_id` | `INTEGER` | 100.0% | Source attribute `agency_id` (VARCHAR; publisher has not released a separate field definition). |
| `rt_shrt_nm` | `INTEGER` | 100.0% | Source attribute `rt_shrt_nm` (VARCHAR; publisher has not released a separate field definition). |
| `rt_long_nm` | `VARCHAR` | 0.0% | Source attribute `rt_long_nm` (VARCHAR; publisher has not released a separate field definition). |
| `route_desc` | `INTEGER` | 100.0% | Source attribute `route_desc` (VARCHAR; publisher has not released a separate field definition). |
| `route_type` | `BIGINT` | 0.0% | Source attribute `route_type` (BIGINT; publisher has not released a separate field definition). |
| `rt_typ_txt` | `VARCHAR` | 0.0% | Source attribute `rt_typ_txt` (VARCHAR; publisher has not released a separate field definition). |
| `route_url` | `INTEGER` | 100.0% | Source attribute `route_url` (VARCHAR; publisher has not released a separate field definition). |
| `rt_color` | `VARCHAR` | 0.0% | Source attribute `rt_color` (VARCHAR; publisher has not released a separate field definition). |
| `rt_col_fmt` | `VARCHAR` | 0.0% | Source attribute `rt_col_fmt` (VARCHAR; publisher has not released a separate field definition). |
| `rt_txt_col` | `INTEGER` | 100.0% | Source attribute `rt_txt_col` (VARCHAR; publisher has not released a separate field definition). |
| `rt_txt_fmt` | `INTEGER` | 100.0% | Source attribute `rt_txt_fmt` (VARCHAR; publisher has not released a separate field definition). |
| `Distance` | `DOUBLE` | 0.0% | Source attribute `Distance` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville / BMetro
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BMetro_Bus_Routes_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BMetro_Bus_Routes_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 12
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
