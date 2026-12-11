# AGENTS.md — FAA Air Navigation Aids (NAVAIDs — Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-navaids/faa-navaids.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-navaids/collection.json`
- **Upstream Source:** https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/NAVAIDSystem/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GLOBAL_ID", "TYPE_CODE", "IDENT", "NAS_USE", "CLASS_TXT"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-navaids/faa-navaids.parquet')
LIMIT 10;
```
