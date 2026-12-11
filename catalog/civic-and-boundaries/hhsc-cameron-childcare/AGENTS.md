# AGENTS.md — TX HHSC Licensed Childcare & Residential Care Operations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hhsc-cameron-childcare/hhsc-cameron-childcare.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hhsc-cameron-childcare/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/HHSC-CCL-Daycare-and-Residential-Operations-Data/bc5r-88dy

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `operation_number`, `city`, `zip`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "operation_id", "operation_type", "operation_number", "operation_name", "programs_provided"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hhsc-cameron-childcare/hhsc-cameron-childcare.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hhsc-cameron-childcare
```
