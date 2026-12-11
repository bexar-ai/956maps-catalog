# USGS Geologic Atlas of Texas (1:250K) — Cameron County

**[Open in data browser](https://956maps.com/#/environment-and-water/usgs-geologic-atlas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USGS / UT Bureau of Economic Geology 1:250,000 surficial geologic unit polygons clipped to Cameron County, mapping Quaternary Rio Grande deltaic deposits, barrier island sands (South Padre & Brazos Islands), eolian clay dunes (lomas), abandoned meander belts (resacas), and Pleistocene Beaumont Formation.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-geologic-atlas/usgs-geologic-atlas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ROCKUNIT_CD` | `VARCHAR` | 0.0% | RockUnit (source field `ROCKUNIT_CD`). |
| `BEG_ORIGIN_CD` | `VARCHAR` | 0.0% | Source attribute `BEG_ORIGIN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `ROCKUNIT_ID` | `VARCHAR` | 0.0% | Source attribute `ROCKUNIT_ID` (VARCHAR; publisher has not released a separate field definition). |
| `C` | `BIGINT` | 0.0% | Source attribute `C` (BIGINT; publisher has not released a separate field definition). |
| `M` | `BIGINT` | 0.0% | Source attribute `M` (BIGINT; publisher has not released a separate field definition). |
| `Y` | `BIGINT` | 0.0% | Source attribute `Y` (BIGINT; publisher has not released a separate field definition). |
| `K` | `BIGINT` | 0.0% | Source attribute `K` (BIGINT; publisher has not released a separate field definition). |
| `PATTERN_ID` | `DOUBLE` | 90.33% | Source attribute `PATTERN_ID` (DOUBLE; publisher has not released a separate field definition). |
| `P_C` | `DOUBLE` | 90.33% | Pattern_C (source field `P_C`). |
| `P_M` | `DOUBLE` | 90.33% | Pattern_M (source field `P_M`). |
| `P_Y` | `DOUBLE` | 90.33% | Pattern_Y (source field `P_Y`). |
| `P_K` | `DOUBLE` | 90.33% | Pattern_K (source field `P_K`). |
| `SHAPE_Length` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Length` (DOUBLE; publisher has not released a separate field definition). |
| `SHAPE_Area` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Area` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS) / UT Bureau of Economic Geology
- **Upstream source:** [https://txgeo.usgs.gov/](https://txgeo.usgs.gov/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 972
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
