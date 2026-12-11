# AGENTS.md — US Census LEHD LODES8 Tract-to-Tract Commute Flows (2023, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-od-2023/census-lodes8-cameron-od-2023.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-od-2023/collection.json`
- **Upstream Source:** https://lehd.ces.census.gov/data/

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `h_tract`, `w_tract`, `h_county_fips`, `w_county_fips`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "h_tract", "w_tract", "S000", "SA01", "SA02"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-od-2023/census-lodes8-cameron-od-2023.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection census-lodes8-cameron-od-2023
```
