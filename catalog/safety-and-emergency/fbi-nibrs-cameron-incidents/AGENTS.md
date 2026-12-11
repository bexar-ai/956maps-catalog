# AGENTS.md — FBI NIBRS Reported Crime Incidents & Offenses — All Cameron County Agencies (2018–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-incidents/fbi-nibrs-cameron-incidents.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-incidents/collection.json`
- **Upstream Source:** https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join on `ori` to `cameron-municipal-crime-rates-2025`, `tx-dps-cameron-crime-by-agency`, and `fbi-cameron-police-staffing`, or on `incident_id` + `ori` to `fbi-nibrs-cameron-arrests`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, year, count(*) AS offenses, count(DISTINCT incident_id) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-incidents/fbi-nibrs-cameron-incidents.parquet')
WHERE year >= 2023
GROUP BY 1, 2
ORDER BY year DESC, offenses DESC
LIMIT 25;

-- Inspect sample rows
SELECT "ori", "agency_name", "agency_type", "municipality", "counties", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-incidents/fbi-nibrs-cameron-incidents.parquet')
LIMIT 10;
```
