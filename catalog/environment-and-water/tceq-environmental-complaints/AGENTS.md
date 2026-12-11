# AGENTS.md — TCEQ Environmental Complaints & Investigations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-environmental-complaints/tceq-environmental-complaints.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-environmental-complaints/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/tdzs-qqjn

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "incid_track_num", "rn", "reg_ent_name", "incid_rcvd_dt", "num_complaining_num"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-environmental-complaints/tceq-environmental-complaints.parquet')
LIMIT 10;
```
