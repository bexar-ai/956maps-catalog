# AGENTS.md — USACE National Channel Framework — Brownsville Ship Channel, Brazos Santiago Pass & GIWW Lines

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-reaches/usace-channel-reaches.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-reaches/collection.json`
- **Upstream Source:** https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/National_Channel_Framework/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "channellineidpk", "channellinetype", "mediaidfk", "sdsfeaturedescription", "sdsfeaturename"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-reaches/usace-channel-reaches.parquet')
LIMIT 10;
```
