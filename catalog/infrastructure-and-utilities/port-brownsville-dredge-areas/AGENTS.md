# AGENTS.md — Port of Brownsville / BIH Dredged Material Placement Areas

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/port-brownsville-dredge-areas/port-brownsville-dredge-areas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/port-brownsville-dredge-areas/collection.json`
- **Upstream Source:** https://services5.arcgis.com/1Q69X8bhNiDzwAVJ/arcgis/rest/services/Brazos_Island_Harbor_Channel_Improvement_Project/FeatureServer/2

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "PA_ID", "PA_Alias", "Project", "Type", "Status"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/port-brownsville-dredge-areas/port-brownsville-dredge-areas.parquet')
LIMIT 10;
```
