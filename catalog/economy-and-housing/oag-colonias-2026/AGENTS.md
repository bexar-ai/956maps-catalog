# AGENTS.md — Texas Office of the Attorney General (OAG) Colonias Boundaries (2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/oag-colonias-2026/oag-colonias-2026.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/oag-colonias-2026/collection.json`
- **Upstream Source:** https://services.arcgis.com/1oF9XVrVYcFTsAKj/arcgis/rest/services/WEBMAP_COMMUNITY_OAG_Colonias_20261016/FeatureServer/34

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "COMM_NM", "ALTERNATEN", "COLONIA_NM"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/oag-colonias-2026/oag-colonias-2026.parquet')
LIMIT 10;
```
