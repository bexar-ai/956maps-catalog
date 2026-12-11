# USGS NHDPlus High-Res Waterbodies & Resacas (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/nhdplus-waterbodies/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USGS National Hydrography Dataset (NHDPlus HR) waterbody polygons clipped to Cameron County, mapping Resaca de la Palma, Resaca del Rancho Viejo, Town Resaca, Loma Alta Lake, Bahia Grande, and Laguna Madre.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/nhdplus-waterbodies/nhdplus-waterbodies.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `PERMANENT_IDENTIFIER` | `VARCHAR` | 0.0% | Source attribute `PERMANENT_IDENTIFIER` (VARCHAR; publisher has not released a separate field definition). |
| `FDATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `FDATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `RESOLUTION` | `BIGINT` | 0.0% | Resolution (source field `RESOLUTION`). |
| `GNIS_ID` | `VARCHAR` | 97.92% | Source attribute `GNIS_ID` (VARCHAR; publisher has not released a separate field definition). |
| `GNIS_NAME` | `VARCHAR` | 97.92% | Source attribute `GNIS_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `AREASQKM` | `DOUBLE` | 0.0% | Source attribute `AREASQKM` (DOUBLE; publisher has not released a separate field definition). |
| `ELEVATION` | `DOUBLE` | 95.11% | Elevation (source field `ELEVATION`). |
| `REACHCODE` | `VARCHAR` | 3.51% | Source attribute `REACHCODE` (VARCHAR; publisher has not released a separate field definition). |
| `FTYPE` | `BIGINT` | 0.0% | FType (source field `FTYPE`). |
| `FCODE` | `BIGINT` | 0.0% | FCode (source field `FCODE`). |
| `VISIBILITYFILTER` | `BIGINT` | 0.0% | VisibilityFilter (source field `VISIBILITYFILTER`). |
| `SHAPE_Length` | `DOUBLE` | 0.0% | Shape_Length (source field `SHAPE_Length`). |
| `SHAPE_Area` | `DOUBLE` | 0.0% | Shape_Area (source field `SHAPE_Area`). |
| `GLOBALID` | `VARCHAR` | 0.0% | Source attribute `GLOBALID` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS National Map)
- **Upstream source:** [https://www.usgs.gov/national-hydrography/nhdplus-high-resolution](https://www.usgs.gov/national-hydrography/nhdplus-high-resolution)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 3,414
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
