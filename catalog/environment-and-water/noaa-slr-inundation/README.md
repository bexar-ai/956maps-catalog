# NOAA Sea Level Rise (SLR) Low-Lying Inundation Areas (1–10 ft, Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/noaa-slr-inundation/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, datum calibration, and runnable DuckDB recipes.

Hydrologically-connected coastal sea level rise (SLR) inundation polygons for **+1 ft, +3 ft, +6 ft, and +10 ft above Mean Higher High Water (MHHW)** strictly clipped to Cameron County, Texas (South Padre Island, Laguna Madre, Port Isabel, Laguna Vista, Boca Chica / Starbase, and the Lower Rio Grande coastal plain).

## Methodology & Data Provenance

NOAA Office for Coastal Management's `dc_slr/slr_{1,3,6,10}ft/MapServer/0` vector endpoints all return the same dissolved 4,327 km² Texas-coast polygon (`OBJECTID=23`) rather than scenario-specific polygons, and `slr_3ft/MapServer/1` returns empty tiles at county extent. To provide accurate, distinct, county-clipped scenarios following NOAA's bathtub-with-hydrologic-connectivity standard:

1. **Elevation source:** Downsampled 10 m grid derived from the catalog's verified 5 m USGS 3DEP bare-earth LiDAR DEM (`imagery-and-elevation/usgs-cameron-lidar-dem`, `EPSG:26914`, NAVD88 meters).
2. **Tidal datum calibration:** Calibrated to **NOAA CO-OPS Port Isabel Tide Gauge `8779770`** (`26.061°N, -97.215°W`), where `MHHW = 1.594 m` and `NAVD88 = 1.435 m` (station datum), giving **`MHHW = +0.159 m NAVD88`**.
3. **Hydrological connectivity:** For each threshold (`MHHW + {1, 3, 6, 10} ft`), only 8-connected pixels directly connected to Laguna Madre, Brazos Santiago Pass, Brownsville Ship Channel, or the Gulf of Mexico shoreline are retained (excluding isolated inland depressions and disconnected resacas).
4. **Geometry cleanup:** 10 m topology-preserving Douglas-Peucker smoothing (`EPSG:26914`) and exact intersection clip to the Cameron County boundary (`census-tiger-cameron-tracts`).

| Scenario | Threshold (NAVD88 m) | Inundated Area (km²) | Inundated Area (sq mi) |
| --- | ---: | ---: | ---: |
| **+1 ft above MHHW** | 0.464 | 691.28 | 266.90 |
| **+3 ft above MHHW** | 1.073 | 765.68 | 295.63 |
| **+6 ft above MHHW** | 1.988 | 917.74 | 354.34 |
| **+10 ft above MHHW** | 3.207 | 1165.13 | 449.86 |

*Note: Inundated area includes Laguna Madre, Bahia Grande, South Bay, Brownsville Ship Channel, and existing tidal flats below MHHW (~589 km²).*

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT slr_ft, threshold_navd88_m, area_km2, area_sq_miles
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-slr-inundation/noaa-slr-inundation.parquet')
ORDER BY slr_ft;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | MultiPolygon coastal inundation extent in EPSG:4326. |
| `slr_ft` | `BIGINT` | 0.0% | Sea level rise scenario height in feet above MHHW (`1`, `3`, `6`, or `10`). |
| `slr_m` | `DOUBLE` | 0.0% | Sea level rise height in meters above MHHW. |
| `threshold_navd88_m` | `DOUBLE` | 0.0% | Elevation threshold in NAVD88 meters (`MHHW + slr_m`). |
| `mhhw_navd88_m` | `DOUBLE` | 0.0% | Port Isabel 8779770 MHHW baseline in NAVD88 meters (`0.159`). |
| `area_km2` | `DOUBLE` | 0.0% | Connected inundated area inside Cameron County (km²). |
| `area_sq_miles` | `DOUBLE` | 0.0% | Connected inundated area inside Cameron County (sq mi). |
| `scenario_label` | `VARCHAR` | 0.0% | Human-readable scenario description. |
| `datum_station` | `VARCHAR` | 0.0% | Reference NOAA CO-OPS tidal benchmark station. |
| `method` | `VARCHAR` | 0.0% | Inundation modeling methodology. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 float32 bounding box struct for row-group pruning. |

## License & Provenance

- **Reference framework & tidal datum:** NOAA Office for Coastal Management (Digital Coast) & NOAA CO-OPS Station `8779770` (Port Isabel)
- **Elevation source:** USGS 3DEP 5 m Bare-Earth LiDAR DEM (`imagery-and-elevation/usgs-cameron-lidar-dem`)
- **Upstream reference:** [https://coast.noaa.gov/slr/](https://coast.noaa.gov/slr/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 4
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.
