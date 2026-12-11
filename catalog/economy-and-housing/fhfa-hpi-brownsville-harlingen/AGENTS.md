# AGENTS.md — FHFA House Price Index (HPI) — Brownsville-Harlingen, TX MSA (15180)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/fhfa-hpi-brownsville-harlingen/fhfa-hpi-brownsville-harlingen.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/fhfa-hpi-brownsville-harlingen/collection.json`
- **Upstream Source:** https://www.fhfa.gov/data/hpi/datasets

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `place_id`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "hpi_type", "hpi_flavor", "frequency", "level", "place_name"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/fhfa-hpi-brownsville-harlingen/fhfa-hpi-brownsville-harlingen.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection fhfa-hpi-brownsville-harlingen
```
