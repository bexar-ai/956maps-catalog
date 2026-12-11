# AGENTS.md — City of Brownsville Building Footprints

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-building-footprints/cob-building-footprints.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-building-footprints/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Building_Footprints_view/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=2048`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "objectid", "total_add", "t_e_meters", "status", "type"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-building-footprints/cob-building-footprints.parquet')
LIMIT 10;
```
