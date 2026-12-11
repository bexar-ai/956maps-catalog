# AGENTS.md — TCEQ Remediation Division Records — VCP, IHWCA, IOP & MSD (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-remediation-sites/tceq-remediation-sites.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-remediation-sites/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/bssc-pq4k

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "pgm_area_cd", "lgl_ident_txt", "comm_recd_sent_dt", "dir_cd", "comm_typ_cd"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-remediation-sites/tceq-remediation-sites.parquet')
LIMIT 10;
```
