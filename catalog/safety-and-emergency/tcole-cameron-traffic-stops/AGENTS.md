# AGENTS.md — TCOLE Racial Profiling & Motor Vehicle Traffic Stops — Cameron County (2011–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tcole-cameron-traffic-stops/tcole-cameron-traffic-stops.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tcole-cameron-traffic-stops/collection.json`
- **Upstream Source:** https://www.tcole.texas.gov/content/racial-profiling-reports

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join on `ori` + `year` to `tx-dps-cameron-crime-by-agency` and `cameron-municipal-crime-rates-2025`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, ori, year, total_stops, search_conducted_yes, search_rate_pct, contraband_hit_rate_pct
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tcole-cameron-traffic-stops/tcole-cameron-traffic-stops.parquet')
WHERE year = 2025 AND total_stops > 0
ORDER BY total_stops DESC
LIMIT 20;

-- Inspect sample rows
SELECT "year", "ori", "department_number", "agency_name", "agency_name_raw", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tcole-cameron-traffic-stops/tcole-cameron-traffic-stops.parquet')
LIMIT 10;
```
