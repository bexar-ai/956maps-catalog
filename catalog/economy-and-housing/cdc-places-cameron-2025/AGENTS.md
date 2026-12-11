# AGENTS.md — CDC PLACES 2025 Chronic Disease, Preventive Care & Health Outcomes by Census Tract (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/cdc-places-cameron-2025/cdc-places-cameron-2025.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/cdc-places-cameron-2025/collection.json`
- **Upstream Source:** https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-Census-Tract-D/cwsq-ngmh

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `tract_geoid`, `TRACT`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "tract_geoid", "NAME", "TRACT", "AREALAND", "total_population"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/cdc-places-cameron-2025/cdc-places-cameron-2025.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection cdc-places-cameron-2025
```
