# NOAA MarineCadastre Laguna Madre Seagrass Habitats (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/noaa-laguna-madre-seagrass/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

NOAA MarineCadastre high-detail coastal seagrass bed polygons in the Lower Laguna Madre, South Bay, and Port Isabel / South Padre Island waters of Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-laguna-madre-seagrass/noaa-laguna-madre-seagrass.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `stateUSPS` | `VARCHAR` | 0.0% | State (source field `stateUSPS`). |
| `aquaticSetting` | `VARCHAR` | 0.0% | Setting (source field `aquaticSetting`). |
| `bioticClass` | `VARCHAR` | 0.0% | Class (source field `bioticClass`). |
| `bioticSubclass` | `VARCHAR` | 0.0% | Subclass (source field `bioticSubclass`). |
| `bioticGroup` | `VARCHAR` | 0.0% | Group (source field `bioticGroup`). |
| `bioticCommunity` | `VARCHAR` | 0.0% | Community (source field `bioticCommunity`). |
| `CMECS` | `VARCHAR` | 0.0% | Source attribute `CMECS` (VARCHAR; publisher has not released a separate field definition). |
| `cover` | `VARCHAR` | 0.0% | Cover (source field `cover`). |
| `species1` | `VARCHAR` | 0.0% | Species (source field `species1`). |
| `species2` | `VARCHAR` | 0.0% | Species2 (source field `species2`). |
| `species3` | `VARCHAR` | 0.0% | Species3 (source field `species3`). |
| `species4` | `VARCHAR` | 0.0% | Species4 (source field `species4`). |
| `species5` | `VARCHAR` | 0.0% | Species5 (source field `species5`). |
| `species6` | `VARCHAR` | 0.0% | Species6 (source field `species6`). |
| `species7` | `VARCHAR` | 0.0% | Species7 (source field `species7`). |
| `sourceRecord` | `VARCHAR` | 0.0% | Source Record (source field `sourceRecord`). |
| `sourceDate` | `VARCHAR` | 0.0% | Source Date (source field `sourceDate`). |
| `acres` | `DOUBLE` | 0.0% | Acres (source field `acres`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** NOAA Office for Coastal Management (MarineCadastre)
- **Upstream source:** [https://marinecadastre.gov/](https://marinecadastre.gov/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 3,063
- **PMTiles zoom range:** z8–z16
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Data Quality & Optimization Notes

- **Survey vintage:** Source seagrass polygons reflect the 2004 NOAA OCM / TPWD Laguna Madre survey (`sourceDate = '2004'`).
- **Cleanup & optimization:** Removed 4 exact duplicate rows and 8 empty/system columns (`species1`–`species7`, `bioticCommunity`, `OBJECTID`), applied 0.5 m Douglas-Peucker simplification + `1e-6°` grid, Hilbert sort, `float32` `bbox`, `ROW_GROUP_SIZE=1024` (3 row groups), ZSTD-15, and PMTiles capped at z14.
