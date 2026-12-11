# AGENTS.md — TEA Statewide A–F School & District Accountability Ratings (SY 2024–2025, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-accountability-2025/tea-cameron-accountability-2025.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-accountability-2025/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Statewide-Accountability-Ratings-2025/nui6-x374

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `district_number`, `district`, `number_of_students`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "district_number", "district", "region", "county", "school_type"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-accountability-2025/tea-cameron-accountability-2025.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tea-cameron-accountability-2025
```
