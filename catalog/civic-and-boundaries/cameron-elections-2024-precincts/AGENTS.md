# AGENTS.md — Cameron County 2024 General Election Precinct Results (Spatial Choropleth)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-elections-2024-precincts/cameron-elections-2024-precincts.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-elections-2024-precincts/collection.json`
- **Upstream Source:** https://doi.org/10.7910/DVN/NYTPDU

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `precinct_num`, `VoterTabul`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "VoterTabul", "precinct_num", "pres_rep_votes", "pres_dem_votes", "pres_other_votes"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-elections-2024-precincts/cameron-elections-2024-precincts.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection cameron-elections-2024-precincts
```
