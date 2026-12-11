# AGENTS.md — Cameron County Official Voting Precincts (2024 — 101 Precincts)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2024/cameron-voting-precincts-2024.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2024/collection.json`
- **Upstream Source:** https://www.cameroncountytx.gov/elections/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `VoterTabul`, `precinct_num`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "VoterTabul", "precinct_num"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2024/cameron-voting-precincts-2024.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection cameron-voting-precincts-2024
```
