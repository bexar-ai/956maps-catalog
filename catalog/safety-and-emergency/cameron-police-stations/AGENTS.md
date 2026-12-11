# AGENTS.md — Cameron County Police Stations, Law Enforcement Agencies & Courthouses

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-police-stations/cameron-police-stations.parquet`
- **PMTiles URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-police-stations/cameron-police-stations.pmtiles`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-police-stations/collection.json`
- **Upstream Source:** https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Local_Law_Enforcement_Locations_RAPT/FeatureServer/0

## Coordinate System & Geography

Native CRS is `EPSG:4326` (WGS84 decimal degrees). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Join on `ori` to `fbi-nibrs-cameron-incidents`, `tx-dps-cameron-crime-by-agency`, and `fbi-cameron-police-staffing`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT city, facility_type, count(*) AS facilities
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-police-stations/cameron-police-stations.parquet')
GROUP BY 1, 2
ORDER BY facilities DESC;

-- Inspect sample features
SELECT "name", "facility_type", "ori", "address", "city", "state"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-police-stations/cameron-police-stations.parquet')
LIMIT 10;
```
