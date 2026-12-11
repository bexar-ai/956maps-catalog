# AGENTS.md — Texas OAG Officer-Involved Shootings — Cameron County (2015–2024)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-officer-shootings/tx-oag-cameron-officer-shootings.parquet`
- **PMTiles URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-officer-shootings/tx-oag-cameron-officer-shootings.pmtiles`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-officer-shootings/collection.json`
- **Upstream Source:** https://oag.my.site.com/oisreports/apex/OISReportsPage

## Coordinate System & Geography

Native CRS is `EPSG:4326` (WGS84 decimal degrees). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, shoot_type, injured_or_deceased, count(*) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-officer-shootings/tx-oag-cameron-officer-shootings.parquet')
GROUP BY 1, 2, 3
ORDER BY incidents DESC;

-- Inspect sample features
SELECT "ois_report_no", "shoot_type", "incident_date", "incident_year", "ori"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-officer-shootings/tx-oag-cameron-officer-shootings.parquet')
LIMIT 10;
```
