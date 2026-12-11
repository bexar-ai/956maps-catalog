# AGENTS.md — FBI Hate Crime Statistics — Cameron County Agencies (1992–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-hate-crimes/fbi-cameron-hate-crimes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-hate-crimes/collection.json`
- **Upstream Source:** https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join on `ori` + `year` to `fbi-cameron-police-staffing` and `tx-dps-cameron-crime-by-agency`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, bias_desc, count(*) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-hate-crimes/fbi-cameron-hate-crimes.parquet')
GROUP BY 1, 2
ORDER BY incidents DESC;

-- Inspect sample rows
SELECT "ori", "agency_name", "agency_type", "municipality", "counties", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-hate-crimes/fbi-cameron-hate-crimes.parquet')
LIMIT 10;
```
