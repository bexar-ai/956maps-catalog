# AGENTS.md — TEA Official Independent School District Boundaries (2026, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-school-districts-2026/tea-cameron-school-districts-2026.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-school-districts-2026/collection.json`
- **Upstream Source:** https://schoolsdata2-tea-texas.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `NAME20`, `NAME`, `NAME2`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID20", "NAME20", "SDLEA", "NAME", "NAME2"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-school-districts-2026/tea-cameron-school-districts-2026.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tea-cameron-school-districts-2026
```
