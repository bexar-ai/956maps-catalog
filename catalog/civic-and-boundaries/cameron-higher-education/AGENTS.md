# AGENTS.md — Higher Education & Technical Campuses (UTRGV, TSC, TSTC Harlingen, OLLU — Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-higher-education/cameron-higher-education.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-higher-education/collection.json`
- **Upstream Source:** https://nces.ed.gov/programs/edge/Geographic/SchoolLocations

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `institution_id`, `zip_code`, `city`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "source_layer", "institution_id", "name", "address", "city"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-higher-education/cameron-higher-education.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection cameron-higher-education
```
