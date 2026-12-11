# City of Brownsville Parks

**[Open in data browser](https://956maps.com/#/environment-and-water/cob-parks-boundaries/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

54 municipal park boundary polygons.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cob-parks-boundaries/cob-parks-boundaries.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `fid` | `BIGINT` | 0.0% | FID (source field `fid`). |
| `adtn_nam` | `VARCHAR` | 0.0% | Source attribute `adtn_nam` (VARCHAR; publisher has not released a separate field definition). |
| `situs_disp` | `VARCHAR` | 1.85% | Source attribute `situs_disp` (VARCHAR; publisher has not released a separate field definition). |
| `acres` | `DOUBLE` | 1.85% | Source attribute `acres` (DOUBLE; publisher has not released a separate field definition). |
| `status` | `VARCHAR` | 7.41% | Status (source field `status`). |
| `comments` | `VARCHAR` | 7.41% | Comments (source field `comments`). |
| `globalid` | `VARCHAR` | 0.0% | Source attribute `globalid` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville Parks & Recreation / GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/COB_Parks_Boundaries_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/COB_Parks_Boundaries_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 54
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
