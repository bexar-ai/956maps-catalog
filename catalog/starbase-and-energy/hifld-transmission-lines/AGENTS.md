# AGENTS.md — HIFLD / ORNL Electric Power Transmission Lines (ERCOT Grid — Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-transmission-lines/hifld-transmission-lines.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-transmission-lines/collection.json`
- **Upstream Source:** https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/US_Electric_Power_Transmission_Lines/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`VOLTAGE` is operating voltage in **kilovolts (kV)** (`-999999` indicates unknown/not reported upstream).

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ID", "TYPE", "STATUS", "NAICS_CODE", "NAICS_DESC"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-transmission-lines/hifld-transmission-lines.parquet')
LIMIT 10;
```
