# AGENTS.md — Texas DPS 'Crime in Texas' Annual Crime by Agency — Cameron County (2019–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-crime-by-agency/tx-dps-cameron-crime-by-agency.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-crime-by-agency/collection.json`
- **Upstream Source:** https://www.dps.texas.gov/section/crime-records/crime-texas

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join on `ori` + `year` to `fbi-nibrs-cameron-incidents`, `fbi-cameron-police-staffing`, and `cameron-municipal-crime-rates-2025`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, population, offenses, rate_per_100k, clearance_pct, violent_offenses, property_offenses
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-crime-by-agency/tx-dps-cameron-crime-by-agency.parquet')
WHERE year = 2025 AND population > 0
ORDER BY rate_per_100k DESC;

-- Inspect sample rows
SELECT "year", "ori", "agency_name", "agency_name_raw", "county", "reporting_county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-crime-by-agency/tx-dps-cameron-crime-by-agency.parquet')
LIMIT 10;
```
