# AGENTS.md — FAA Class Airspace Boundaries (Cameron County — BRO & HRL Controlled Airspace)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-class-airspace/faa-class-airspace.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-class-airspace/collection.json`
- **Upstream Source:** https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/Class_Airspace/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`LOWER_VAL` and `UPPER_VAL` altitude floors/ceilings are reported in **feet** (`LOWER_UOM`/`UPPER_UOM`, typically MSL or SFC).

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GLOBAL_ID", "IDENT", "ICAO_ID", "NAME", "UPPER_DESC"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-class-airspace/faa-class-airspace.parquet')
LIMIT 10;
```

## Units & Sentinel Notes

- `UPPER_VAL = NULL` represents FAA `-9998` (up to overlying airspace).
- Check `LOWER_UOM`/`UPPER_UOM`: Class C/D/E are in feet (`FT`), while Class A `UPPER_VAL = 600` is in Flight Levels (`FL` = 60,000 ft).
