# AGENTS.md — RGVMPO Highway Freight & Intermodal Network

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-freight-network/rgvmpo-freight-network.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-freight-network/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/2024_Freight_and_Intermodal_Planning/FeatureServer/3

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "RTE_NM"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-freight-network/rgvmpo-freight-network.parquet')
LIMIT 10;
```
