# TPWD State Parks & Las Palomas Wildlife Management Areas (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tpwd-state-parks-wmas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Parks & Wildlife Department (TPWD) State Parks and Wildlife Management Area (WMA) boundaries in Cameron County, covering Resaca de la Palma State Park (World Birding Center) and 8 Las Palomas WMA Tamaulipan thornscrub units (Arroyo Colorado, Longoria, Ebony, Anacua, Carricitos, Tucker-DeShazo, Tucker, Voshell).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-state-parks-wmas/tpwd-state-parks-wmas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `County1` | `VARCHAR` | 0.0% | Source attribute `County1` (VARCHAR; publisher has not released a separate field definition). |
| `County2` | `VARCHAR` | 0.0% | Source attribute `County2` (VARCHAR; publisher has not released a separate field definition). |
| `County3` | `VARCHAR` | 0.0% | Source attribute `County3` (VARCHAR; publisher has not released a separate field definition). |
| `County4` | `VARCHAR` | 0.0% | Source attribute `County4` (VARCHAR; publisher has not released a separate field definition). |
| `Owner` | `VARCHAR` | 0.0% | Source attribute `Owner` (VARCHAR; publisher has not released a separate field definition). |
| `SrcName` | `VARCHAR` | 0.0% | Source attribute `SrcName` (VARCHAR; publisher has not released a separate field definition). |
| `Acres` | `BIGINT` | 0.0% | Source attribute `Acres` (BIGINT; publisher has not released a separate field definition). |
| `SHAPE_Leng` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Le_1` | `DOUBLE` | 0.0% | Source attribute `Shape_Le_1` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Parks & Wildlife Department (TPWD) / TxDOT ENV
- **Upstream source:** [https://tpwd.texas.gov/gis/](https://tpwd.texas.gov/gis/)
- **License:** `other` ([Terms of Use](https://tpwd.texas.gov/gis/))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 9
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
