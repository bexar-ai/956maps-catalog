# City of Brownsville Resacas

**[Open in data browser](https://956maps.com/#/environment-and-water/cob-resacas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

1,413 Brownsville resaca (oxbow lake) polygons with type, depth, potable supply, and storm intake attributes.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cob-resacas/cob-resacas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE_Leng` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `SHAPE_Area` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Area` (DOUBLE; publisher has not released a separate field definition). |
| `Type` | `BIGINT` | 0.0% | Source attribute `Type` (BIGINT; publisher has not released a separate field definition). |
| `Depth` | `BIGINT` | 0.0% | Source attribute `Depth` (BIGINT; publisher has not released a separate field definition). |
| `Potable_su` | `VARCHAR` | 0.0% | Source attribute `Potable_su` (VARCHAR; publisher has not released a separate field definition). |
| `Storm_inta` | `VARCHAR` | 0.0% | Source attribute `Storm_inta` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Resacas/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Resacas/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 1,413
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.
