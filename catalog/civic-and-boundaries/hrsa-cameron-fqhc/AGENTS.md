# AGENTS.md — HRSA Federally Qualified Health Centers & Safety-Net Clinics (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-fqhc/hrsa-cameron-fqhc.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-fqhc/collection.json`
- **Upstream Source:** https://data.hrsa.gov/data/download

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `Site Postal Code`, `Site City`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Health Center Type", "Health Center Number", "BHCMIS Organization Identification Number", "BPHC Assigned Number", "Site Name"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-fqhc/hrsa-cameron-fqhc.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hrsa-cameron-fqhc
```
