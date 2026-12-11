# AGENTS.md — City of Brownsville Issued Building Permits

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-building-permits/cob-building-permits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-building-permits/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Issued_Building_Permits_view/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "PermitNumber", "PermitCategory", "PermitType", "Address", "PermitStatus"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-building-permits/cob-building-permits.parquet')
LIMIT 10;
```
