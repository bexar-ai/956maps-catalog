# AGENTS.md — Port of Brownsville / Brazos Island Harbor (BIH) Ship Channel

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/port-brownsville-ship-channel/port-brownsville-ship-channel.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/port-brownsville-ship-channel/collection.json`
- **Upstream Source:** https://services5.arcgis.com/1Q69X8bhNiDzwAVJ/arcgis/rest/services/Brazos_Island_Harbor_Channel_Improvement_Project/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "channelLin", "Channel_Co", "Name"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/port-brownsville-ship-channel/port-brownsville-ship-channel.parquet')
LIMIT 10;
```
