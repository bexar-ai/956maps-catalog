# AGENTS.md — BLS Quarterly Census of Employment & Wages (QCEW) — Cameron County (2025 Annual)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/bls-qcew-cameron-2025/bls-qcew-cameron-2025.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/bls-qcew-cameron-2025/collection.json`
- **Upstream Source:** https://www.bls.gov/cew/

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `area_fips`, `industry_code`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "area_fips", "own_code", "industry_code", "agglvl_code", "size_code"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/bls-qcew-cameron-2025/bls-qcew-cameron-2025.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection bls-qcew-cameron-2025
```
