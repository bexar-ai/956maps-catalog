# AGENTS.md — City of Brownsville Thoroughfare Plan (2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-thoroughfare-plan/cob-thoroughfare-plan.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-thoroughfare-plan/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BTX_Thoroughfare_Plan_2026___3October2023__Res2023_115_WFL1/FeatureServer/2

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "NAME", "StudyArea", "ATG_PPug", "Class"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-thoroughfare-plan/cob-thoroughfare-plan.parquet')
LIMIT 10;
```
