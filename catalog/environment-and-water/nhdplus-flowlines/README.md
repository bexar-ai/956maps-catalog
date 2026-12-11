# USGS NHDPlus High-Res Hydrography Flowlines (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/nhdplus-flowlines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USGS National Hydrography Dataset (NHDPlus HR) flowline network clipped to Cameron County, mapping the Rio Grande, Arroyo Colorado, resaca channels, irrigation canals, and coastal drainage ditches.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/nhdplus-flowlines/nhdplus-flowlines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `permanent_identifier` | `VARCHAR` | 0.0% | PERMANENT_IDENTIFIER (source field `permanent_identifier`). |
| `fdate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | FDATE (source field `fdate`). |
| `resolution` | `BIGINT` | 0.0% | Resolution (source field `resolution`). |
| `gnis_id` | `VARCHAR` | 96.85% | GNIS_ID (source field `gnis_id`). |
| `gnis_name` | `VARCHAR` | 96.85% | GNIS_NAME (source field `gnis_name`). |
| `lengthkm` | `DOUBLE` | 0.0% | LENGTHKM (source field `lengthkm`). |
| `reachcode` | `VARCHAR` | 0.0% | REACHCODE (source field `reachcode`). |
| `flowdir` | `BIGINT` | 0.0% | FlowDir (source field `flowdir`). |
| `wbarea_permanent_identifier` | `VARCHAR` | 77.46% | WBAREA_PERMANENT_IDENTIFIER (source field `wbarea_permanent_identifier`). |
| `ftype` | `BIGINT` | 0.0% | FType (source field `ftype`). |
| `fcode` | `BIGINT` | 0.0% | FCode (source field `fcode`). |
| `innetwork` | `BIGINT` | 0.0% | InNetwork (source field `innetwork`). |
| `mainpath` | `BIGINT` | 0.0% | MainPath (source field `mainpath`). |
| `visibilityfilter` | `BIGINT` | 0.0% | VisibilityFilter (source field `visibilityfilter`). |
| `Shape_Length` | `DOUBLE` | 0.0% | SHAPE_Length (source field `Shape_Length`). |
| `globalid` | `VARCHAR` | 0.0% | GLOBALID (source field `globalid`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS National Map)
- **Upstream source:** [https://www.usgs.gov/national-hydrography/nhdplus-high-resolution](https://www.usgs.gov/national-hydrography/nhdplus-high-resolution)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 7,517
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
