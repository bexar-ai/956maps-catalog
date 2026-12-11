# AGENTS.md — Cameron County Hospitals & Acute Care Medical Centers

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-hospitals/cameron-hospitals.parquet`
- **PMTiles URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-hospitals/cameron-hospitals.pmtiles`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-hospitals/collection.json`
- **Upstream Source:** https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Region_6_Hospitals_HIFLD/FeatureServer/0

## Coordinate System & Geography

Native CRS is `EPSG:4326` (WGS84 decimal degrees). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT name, city, facility_type, status, beds, trauma_level, helipad
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-hospitals/cameron-hospitals.parquet')
ORDER BY beds DESC NULLS LAST;

-- Inspect sample features
SELECT "name", "facility_type", "status", "owner_type", "beds", "trauma_level"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-hospitals/cameron-hospitals.parquet')
LIMIT 10;
```
