# AGENTS.md — NOAA Sea Level Rise (SLR) Low-Lying Inundation Areas (1–10 ft, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-slr-inundation/noaa-slr-inundation.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-slr-inundation/collection.json`
- **Upstream Reference:** https://coast.noaa.gov/slr/

## Coordinate System & Methodology Notes

- Stored in WGS84 (`EPSG:4326`) GeoParquet 1.1 with `float32` `bbox` covering column (`ZSTD` level 15).
- Derived from the catalog's 5 m USGS 3DEP LiDAR DEM (`imagery-and-elevation/usgs-cameron-lidar-dem`, downsampled to 10 m) using 8-connected hydrological connectivity to the Gulf of Mexico and Laguna Madre, calibrated to NOAA Port Isabel tide gauge `8779770` (`MHHW = +0.159 m NAVD88`).
- All 4 rows (`slr_ft = 1, 3, 6, 10`) have distinct, strictly monotonically increasing polygons (`691.28 < 765.68 < 917.74 < 1165.13` km²) clipped to Cameron County.
- Note: Polygons include existing open water / tidal flats below MHHW (`~589` km²). To isolate newly inundated dry land, intersect with dry land or filter `usgs-cameron-lidar-dem > 0.159`.
- Reproject to `EPSG:26914` (UTM 14N, meters) or `EPSG:2279` (Texas South, US survey feet) for area/distance calculations.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Compare inundation scenarios
SELECT slr_ft, scenario_label, area_km2, area_sq_miles
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-slr-inundation/noaa-slr-inundation.parquet')
ORDER BY slr_ft;

-- Check minimum SLR scenario inundating a coordinate (e.g., Starbase / Boca Chica)
SELECT min(slr_ft) AS first_inundated_slr_ft
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-slr-inundation/noaa-slr-inundation.parquet')
WHERE ST_Intersects(geometry, ST_Point(-97.156, 25.997));
```
