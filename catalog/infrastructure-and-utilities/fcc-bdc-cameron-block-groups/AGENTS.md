# AGENTS.md — FCC Broadband Data Collection (BDC) Availability by Census Block Group (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-block-groups/fcc-bdc-cameron-block-groups.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-block-groups/collection.json`
- **Upstream Source:** https://broadbandmap.fcc.gov/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID", "CountyName", "StateName", "StateAbbr", "TractGEOID"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-block-groups/fcc-bdc-cameron-block-groups.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection fcc-bdc-cameron-block-groups
```
