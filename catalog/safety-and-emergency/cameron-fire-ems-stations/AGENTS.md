# AGENTS.md — Cameron County Fire Stations & EMS / Ambulance Facilities

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-fire-ems-stations/cameron-fire-ems-stations.parquet`
- **PMTiles URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-fire-ems-stations/cameron-fire-ems-stations.pmtiles`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-fire-ems-stations/collection.json`
- **Upstream Source:** https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer/16

## Coordinate System & Geography

Native CRS is `EPSG:4326` (WGS84 decimal degrees). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT city, facility_type, count(*) AS stations
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-fire-ems-stations/cameron-fire-ems-stations.parquet')
GROUP BY 1, 2
ORDER BY stations DESC;

-- Inspect sample features
SELECT "permanent_id", "name", "facility_type", "address", "city", "state"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-fire-ems-stations/cameron-fire-ems-stations.parquet')
LIMIT 10;
```
