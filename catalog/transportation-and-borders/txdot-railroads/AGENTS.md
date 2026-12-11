# AGENTS.md — TxDOT Railroads (incl. Port of Brownsville BRG Shortline, UP, BNSF)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-railroads/txdot-railroads.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-railroads/collection.json`
- **Upstream Source:** https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/Texas_Railroads/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FRA_ARCID", "FROM_FRA_NODE", "TO_FRA_NODE", "STATE_FIPS_CD", "STATE_FIPS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-railroads/txdot-railroads.parquet')
LIMIT 10;
```
