# AGENTS.md — TxDOT Commercial Seaports (Port of Brownsville & Port Isabel)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-seaports/txdot-seaports.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-seaports/collection.json`
- **Upstream Source:** https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/TxDOT_Seaports/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "PORT_NM", "PORT_TYPE", "MRD_Facilities", "Current_Channel_Depth"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-seaports/txdot-seaports.parquet')
LIMIT 10;
```
