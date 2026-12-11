# FAA Digital Obstacle File (DOF) — Starbase Launch Towers, Megabays & Wind Turbines

**[Open in data browser](https://956maps.com/#/starbase-and-energy/faa-digital-obstacles/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Federal Aviation Administration (FAA) Digital Obstacle File (DOF) towers, wind turbines, and man-made vertical obstructions inside Cameron County, Texas (773 obstacles with AGL/AMSL heights in feet, lighting, and marking attributes).

## Units & Domain Notes

**Heights are strictly in FEET**: `AGL` is structure height in **feet above ground level** (e.g., Mechazilla = `502` ft AGL) and `AMSL` is top elevation in **feet above mean sea level** (divide by `3.28084` for meters). Trailing whitespace on string fields (`Type_Code`, `City`) has been trimmed.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-digital-obstacles/faa-digital-obstacles.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `OAS_Number` | `VARCHAR` | 0.0% | FAA Obstacle Assessment System unique identifier (e.g., `48-210367` = Starbase Mechazilla Launch Tower). |
| `Verified` | `VARCHAR` | 0.0% | Source attribute `Verified` (VARCHAR; publisher has not released a separate field definition). |
| `Country` | `VARCHAR` | 0.0% | Source attribute `Country` (VARCHAR; publisher has not released a separate field definition). |
| `State` | `VARCHAR` | 0.0% | Source attribute `State` (VARCHAR; publisher has not released a separate field definition). |
| `City` | `VARCHAR` | 0.0% | Source attribute `City` (VARCHAR; publisher has not released a separate field definition). |
| `Lat_DMS` | `VARCHAR` | 0.0% | Source attribute `Lat_DMS` (VARCHAR; publisher has not released a separate field definition). |
| `Long_DMS` | `VARCHAR` | 0.0% | Source attribute `Long_DMS` (VARCHAR; publisher has not released a separate field definition). |
| `Lat_DD` | `VARCHAR` | 0.0% | Source attribute `Lat_DD` (VARCHAR; publisher has not released a separate field definition). |
| `Long_DD` | `VARCHAR` | 0.0% | Source attribute `Long_DD` (VARCHAR; publisher has not released a separate field definition). |
| `Type_Code` | `VARCHAR` | 0.0% | FAA obstacle structure type code (`TOWER`, `BLDG`, `WINDMILL`, `STACK`, `CRANE`, etc.). |
| `Quantity` | `VARCHAR` | 0.0% | Source attribute `Quantity` (VARCHAR; publisher has not released a separate field definition). |
| `AGL` | `BIGINT` | 0.0% | Obstacle height above ground level in **feet** (FAA DOF). |
| `AMSL` | `BIGINT` | 0.0% | Obstacle elevation above mean sea level in **feet** (FAA DOF). |
| `Lighting` | `VARCHAR` | 0.0% | FAA obstacle lighting type code (`R` = red, `D` = medium intensity white & red, `S` = high intensity white, `N` = none). |
| `Horizontal` | `VARCHAR` | 0.78% | Source attribute `Horizontal` (VARCHAR; publisher has not released a separate field definition). |
| `Vertical` | `VARCHAR` | 0.78% | Source attribute `Vertical` (VARCHAR; publisher has not released a separate field definition). |
| `Marking` | `VARCHAR` | 0.0% | Source attribute `Marking` (VARCHAR; publisher has not released a separate field definition). |
| `Study` | `VARCHAR` | 20.05% | Source attribute `Study` (VARCHAR; publisher has not released a separate field definition). |
| `Action` | `VARCHAR` | 0.0% | Source attribute `Action` (VARCHAR; publisher has not released a separate field definition). |
| `Date` | `VARCHAR` | 0.0% | Source attribute `Date` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Filtered cleanly to Cameron County using the dissolved TIGER Cameron County boundary, removing 708 out-of-county features (Willacy County, Hidalgo County, and 9 Mexican obstacles) from the 1,481-row bounding-box extract (`773` Cameron County obstacles retained).
- Obstacle elevations (`AGL` and `AMSL`) are in **feet** per FAA Digital Obstacle File (DOF) conventions. `Date` uses FAA Julian `YYYYDDD` strings (e.g., `2018027`).
- Upstream FAA DOF misspells Harlingen as `'HARLENGEN'` on multiple records; trailing whitespace was trimmed across all text columns.

## License & Provenance

- **Producer:** Federal Aviation Administration (FAA ADDS)
- **Upstream source:** [https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/Digital_Obstacle_File/FeatureServer/0](https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/Digital_Obstacle_File/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `773`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
