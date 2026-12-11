# AGENTS.md — CMS Healthcare Providers: Hospitals, 5-Star Nursing Homes & Dialysis Facilities (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cms-cameron-healthcare-providers/cms-cameron-healthcare-providers.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cms-cameron-healthcare-providers/collection.json`
- **Upstream Source:** https://data.cms.gov/provider-data/

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `zip_code`, `city`, `facility_id`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "provider_category", "facility_id", "facility_name", "address", "city"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cms-cameron-healthcare-providers/cms-cameron-healthcare-providers.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection cms-cameron-healthcare-providers
```
