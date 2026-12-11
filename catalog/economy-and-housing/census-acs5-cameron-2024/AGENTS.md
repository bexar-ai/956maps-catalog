# AGENTS.md — US Census ACS 5-Year Demographics, Income, Housing & Well-Being by Tract (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-acs5-cameron-2024/census-acs5-cameron-2024.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-acs5-cameron-2024/collection.json`
- **Upstream Source:** https://www.census.gov/programs-surveys/acs

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID", "NAME", "ALAND", "AWATER", "State"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-acs5-cameron-2024/census-acs5-cameron-2024.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection census-acs5-cameron-2024
```
