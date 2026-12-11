# AGENTS.md — HIFLD Electric Power Substations (Cameron County ERCOT Grid Nodes)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-substations/hifld-substations.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-substations/collection.json`
- **Upstream Source:** https://services6.arcgis.com/OO2s4OoyCZkYJ6oE/arcgis/rest/services/Substations/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`MAX_VOLT` and `MIN_VOLT` are substation voltages in **kilovolts (kV)** (`-999999` = unknown upstream).

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ID", "NAME", "CITY", "STATE", "ZIP"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-substations/hifld-substations.parquet')
LIMIT 10;
```
