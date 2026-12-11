# AGENTS.md — FBI Cargo Theft Offenses — Cameron County (2016–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-cargo-theft/fbi-cameron-cargo-theft.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-cargo-theft/collection.json`
- **Upstream Source:** https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT ori, agency_name, year, count(*) AS records FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-cargo-theft/fbi-cameron-cargo-theft.parquet') GROUP BY 1, 2, 3 ORDER BY year DESC;

-- Inspect sample rows
SELECT "ori", "agency_name", "agency_type", "municipality", "counties", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-cargo-theft/fbi-cameron-cargo-theft.parquet')
LIMIT 10;
```
