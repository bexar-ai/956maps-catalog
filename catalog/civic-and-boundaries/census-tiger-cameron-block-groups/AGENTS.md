# AGENTS.md — US Census TIGERweb Census Block Groups (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/census-tiger-cameron-block-groups/census-tiger-cameron-block-groups.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/census-tiger-cameron-block-groups/collection.json`
- **Upstream Source:** https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID`, `TRACT`, `BLKGRP`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "MTFCC", "OID", "GEOID", "STATE", "COUNTY"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/census-tiger-cameron-block-groups/census-tiger-cameron-block-groups.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection census-tiger-cameron-block-groups
```
