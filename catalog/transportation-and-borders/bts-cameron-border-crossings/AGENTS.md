# AGENTS.md — BTS International Border Crossing Entry Data — Brownsville & Progreso POEs (1996–2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-cameron-border-crossings/bts-cameron-border-crossings.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-cameron-border-crossings/collection.json`
- **Upstream Source:** https://data.transportation.gov/Research-and-Statistics/Border-Crossing-Entry-Data/keg4-3bc2

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `port_code`, `port_name`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "port_name", "state", "port_code", "border", "date"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-cameron-border-crossings/bts-cameron-border-crossings.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection bts-cameron-border-crossings
```
