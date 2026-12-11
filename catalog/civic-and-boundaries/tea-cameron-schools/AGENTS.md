# AGENTS.md — TEA Public & Charter School Campuses with 2025 A–F Ratings (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-schools/tea-cameron-schools.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-schools/collection.json`
- **Upstream Source:** https://schoolsdata2-tea-texas.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `id`, `district_name`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "id", "district_name", "entity_cd", "campus_type", "low_grade"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-schools/tea-cameron-schools.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tea-cameron-schools
```
