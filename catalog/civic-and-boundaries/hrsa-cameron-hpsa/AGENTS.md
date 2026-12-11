# AGENTS.md — HRSA Health Professional Shortage Areas — Primary, Mental & Dental (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-hpsa/hrsa-cameron-hpsa.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-hpsa/collection.json`
- **Upstream Source:** https://data.hrsa.gov/data/download

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `Common State County FIPS Code`, `HPSA Source Identification Number`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "HPSA Name", "HPSA ID", "Designation Type", "HPSA Discipline Class", "HPSA Score"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-hpsa/hrsa-cameron-hpsa.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hrsa-cameron-hpsa
```
