# AGENTS.md — CEQ Climate & Economic Justice Screening Tool (CEJST / Justice40) Tracts (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/cejst-justice40-cameron/cejst-justice40-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/cejst-justice40-cameron/collection.json`
- **Upstream Source:** https://screeningtool.geoplatform.gov/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID10`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID10", "SF", "CF", "DF_PFS", "AF_PFS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cejst-justice40-cameron/cejst-justice40-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection cejst-justice40-cameron
```

## Tract Vintage Caveat (`GEOID10` vs 2020 Tracts)

- This collection uses **2010 Census tracts (`GEOID10`, 86 tracts)**. Only 60/86 match 2020 `GEOID` strings in `census-tiger-cameron-tracts` (122 tracts) or `census-acs5-cameron-2024`.
- Do NOT direct-join `GEOID10 = GEOID` against 2020-vintage tables without a spatial join or Census 2010->2020 crosswalk.
- `SN_T` and `HRS_ET` are 100% `NULL` in Cameron County (blank upstream strings normalized to `NULL`).
