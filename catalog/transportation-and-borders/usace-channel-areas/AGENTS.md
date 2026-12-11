# AGENTS.md — USACE National Channel Framework — Federal Navigation Channel Areas (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-areas/usace-channel-areas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-areas/collection.json`
- **Upstream Source:** https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/National_Channel_Framework/FeatureServer/1

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "channelareaidpk", "mediaidfk", "sdsid", "sdsmetadataid", "sourceprojection"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-areas/usace-channel-areas.parquet')
LIMIT 10;
```
