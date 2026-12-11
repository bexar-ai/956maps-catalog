# AGENTS.md — FCC Broadband Data Collection (BDC) Availability by H3-8 Hexagon (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-h3/fcc-bdc-cameron-h3.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-h3/collection.json`
- **Upstream Source:** https://broadbandmap.fcc.gov/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID", "TotalBSLs", "UnservedBSLs", "UnderservedBSLs", "ServedBSLs"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-h3/fcc-bdc-cameron-h3.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection fcc-bdc-cameron-h3
```
