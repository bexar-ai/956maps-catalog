# AGENTS.md — FAA / USDOT Commercial Spaceports — SpaceX Boca Chica (Starbase TX)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/bts-ntad-spaceports-starbase/bts-ntad-spaceports-starbase.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/bts-ntad-spaceports-starbase/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Spaceports/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Name", "Address", "State", "License", "Launch_Type"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/bts-ntad-spaceports-starbase/bts-ntad-spaceports-starbase.parquet')
LIMIT 10;
```
