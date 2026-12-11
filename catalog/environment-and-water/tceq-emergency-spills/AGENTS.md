# AGENTS.md — TCEQ Emergency Response & Industrial Spill Incidents (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-emergency-spills/tceq-emergency-spills.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-emergency-spills/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/xagr-a3x2

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Units & Caveats

`lat_dec_coord_num` and `long_dec_coord_num` are WGS84 decimal degrees where populated (~128 geocoded rows); `amt_num` is reported release quantity.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "cn", "princ_name", "rn", "reg_ent_name", "phys_loc_desc_txt"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-emergency-spills/tceq-emergency-spills.parquet')
LIMIT 10;
```
