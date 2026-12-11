# AGENTS.md — USACE Principal Ports — Port of Brownsville (#41) & Port of Harlingen (#123)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-principal-ports/usace-principal-ports.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-principal-ports/collection.json`
- **Upstream Source:** https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Principal_Ports/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

Cargo throughput columns (`TOTAL`, `DOMESTIC`, `FOREIGN_`, `IMPORTS`, `EXPORTS`) are in **short tons** (2,000 lbs).

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "RANK", "PORT", "TYPE", "PORTNAME"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-principal-ports/usace-principal-ports.parquet')
LIMIT 10;
```
