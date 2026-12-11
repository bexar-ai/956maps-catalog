# AGENTS.md — HUD / Texas Border Colonias Communities

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-colonias-points/hud-colonias-points.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-colonias-points/collection.json`
- **Upstream Source:** https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/COLONIAS_COMMUNITIES/FeatureServer/2

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "STUSAB", "NAME", "ID"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-colonias-points/hud-colonias-points.parquet')
LIMIT 10;
```
