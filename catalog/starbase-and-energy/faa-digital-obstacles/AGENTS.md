# AGENTS.md — FAA Digital Obstacle File (DOF) — Starbase Launch Towers, Megabays & Wind Turbines

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-digital-obstacles/faa-digital-obstacles.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-digital-obstacles/collection.json`
- **Upstream Source:** https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/Digital_Obstacle_File/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

**Heights are strictly in FEET**: `AGL` is structure height in **feet above ground level** (e.g., Mechazilla = `502` ft AGL) and `AMSL` is top elevation in **feet above mean sea level** (divide by `3.28084` for meters). Trailing whitespace on string fields (`Type_Code`, `City`) has been trimmed.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OAS_Number", "Verified", "Country", "State", "City"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-digital-obstacles/faa-digital-obstacles.parquet')
LIMIT 10;
```
