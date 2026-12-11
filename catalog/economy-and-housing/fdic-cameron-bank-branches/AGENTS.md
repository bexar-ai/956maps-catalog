# AGENTS.md — FDIC Insured Retail Bank Branches (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/fdic-cameron-bank-branches/fdic-cameron-bank-branches.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/fdic-cameron-bank-branches/collection.json`
- **Upstream Source:** https://banks.data.fdic.gov/docs/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `CERT`, `UNINUM`, `ZIP`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ZIP", "CBSA_NO", "ACQDATE", "CBSA_METRO_NAME", "BKCLASS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/fdic-cameron-bank-branches/fdic-cameron-bank-branches.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection fdic-cameron-bank-branches
```
