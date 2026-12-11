# TPWD State Park Trails (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tpwd-state-park-trails/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Parks & Wildlife Department (TPWD) official state park trails in Cameron County, including the Resaca de la Palma State Park hiking, birding, and tram trail network.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-state-park-trails/tpwd-state-park-trails.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ParkName` | `VARCHAR` | 0.0% | Park Name (source field `ParkName`). |
| `Official` | `VARCHAR` | 0.0% | Source attribute `Official` (VARCHAR; publisher has not released a separate field definition). |
| `Name1` | `VARCHAR` | 0.0% | Primary Name (source field `Name1`). |
| `TrailUse` | `VARCHAR` | 0.0% | Trail Use Type (source field `TrailUse`). |
| `LengthMI` | `DOUBLE` | 0.0% | Length MI (source field `LengthMI`). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape_Length` | `DOUBLE` | 0.0% | Source attribute `Shape_Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Parks & Wildlife Department (TPWD)
- **Upstream source:** [https://tpwd.texas.gov/gis/](https://tpwd.texas.gov/gis/)
- **License:** `other` ([Terms of Use](https://tpwd.texas.gov/gis/))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 91
- **PMTiles zoom range:** z8–z13
- **Mirror sync timestamp:** See `updated` in `collection.json`.
