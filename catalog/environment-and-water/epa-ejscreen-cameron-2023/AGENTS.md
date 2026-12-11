# AGENTS.md — EPA EJScreen Environmental Justice Indicators by Block Group (2023, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-cameron-2023/epa-ejscreen-cameron-2023.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-cameron-2023/collection.json`
- **Upstream Source:** https://pedp-ejscreen.azurewebsites.net/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `ID`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ID", "STATE_NAME", "ST_ABBREV", "CNTY_NAME", "REGION"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-cameron-2023/epa-ejscreen-cameron-2023.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection epa-ejscreen-cameron-2023
```
