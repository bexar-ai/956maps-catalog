# AGENTS.md — Cameron County Municipal & Unincorporated Crime Rates (2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-municipal-crime-rates-2025/cameron-municipal-crime-rates-2025.parquet`
- **PMTiles URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-municipal-crime-rates-2025/cameron-municipal-crime-rates-2025.pmtiles`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-municipal-crime-rates-2025/collection.json`
- **Upstream Source:** https://www.dps.texas.gov/section/crime-records/crime-texas

## Coordinate System & Geography

Native CRS is `EPSG:4326` (WGS84 decimal degrees). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Join on `ori` to `tx-dps-cameron-crime-by-agency`, `fbi-nibrs-cameron-incidents`, `fbi-cameron-police-staffing`, and `tcole-cameron-traffic-stops`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT municipality, agency_name, population, offenses, rate_per_100k, clearance_pct, tcole_2025_stops, reporting_status
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-municipal-crime-rates-2025/cameron-municipal-crime-rates-2025.parquet')
ORDER BY rate_per_100k DESC NULLS LAST;

-- Inspect sample features
SELECT "municipality", "jurisdiction_type", "ori", "agency_name", "county", "year"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-municipal-crime-rates-2025/cameron-municipal-crime-rates-2025.parquet')
LIMIT 10;
```
