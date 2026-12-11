# AGENTS.md — TCEQ Leaking Petroleum Storage Tank (LPST) Sites (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-lpst-sites/tceq-lpst-sites.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-lpst-sites/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/hedz-nn4q

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "lpst_id", "ref_num", "pst_reg", "site_name", "site_address"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-lpst-sites/tceq-lpst-sites.parquet')
LIMIT 10;
```
