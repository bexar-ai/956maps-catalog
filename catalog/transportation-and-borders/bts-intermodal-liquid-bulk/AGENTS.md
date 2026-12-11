# AGENTS.md — BTS NTAD Intermodal Freight Facilities — Liquid Bulk Terminals (Port of Brownsville)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-liquid-bulk/bts-intermodal-liquid-bulk.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-liquid-bulk/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Liquid_Bulk/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "UID", "NAV_UNIT_I", "Source_URL", "Operator_Name", "Additional_Operator_ID_Info"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-liquid-bulk/bts-intermodal-liquid-bulk.parquet')
LIMIT 10;
```
