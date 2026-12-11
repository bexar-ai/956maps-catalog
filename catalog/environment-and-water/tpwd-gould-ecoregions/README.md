# TPWD Gould Ecoregions of Texas (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tpwd-gould-ecoregions/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Gould Vegetational Areas / Ecoregions of Texas polygons clipped to Cameron County, delineating the Gulf Coast Prairies & Marshes and South Texas Plains ecological transition.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-gould-ecoregions/tpwd-gould-ecoregions.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `NameCAPS` | `VARCHAR` | 0.0% | Source attribute `NameCAPS` (VARCHAR; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `RegionNum` | `VARCHAR` | 0.0% | Source attribute `RegionNum` (VARCHAR; publisher has not released a separate field definition). |
| `SqMiCalc` | `DOUBLE` | 0.0% | Source attribute `SqMiCalc` (DOUBLE; publisher has not released a separate field definition). |
| `AcresCalc` | `DOUBLE` | 0.0% | Source attribute `AcresCalc` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Area` | `DOUBLE` | 0.0% | Source attribute `Shape_Area` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Parks & Wildlife Department (TPWD)
- **Upstream source:** [https://tpwd.texas.gov/gis/](https://tpwd.texas.gov/gis/)
- **License:** `other` ([Terms of Use](https://tpwd.texas.gov/gis/))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 2
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.
