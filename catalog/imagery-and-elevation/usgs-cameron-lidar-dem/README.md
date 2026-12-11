# USGS 3DEP Coastal LiDAR Bare-Earth DEM (Cameron County, 5m)

**[Open in data browser](https://956maps.com/#/imagery-and-elevation/usgs-cameron-lidar-dem/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS/vertical datum conventions, elevation conversion formulas, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Countywide **5-meter bare-earth Digital Elevation Model (DEM)** covering Cameron County, Texas (FIPS `48061`). Built by mosaicking **91 USGS 3DEP 1-meter airborne LiDAR DEM tiles** hosted on USGS S3 (`43` tiles from `TX_LowerRioGrande_D22` published September 2024 prioritized on top of `48` tiles from `TX_South_B8_2018` to complete full western county coverage), area-averaged to `5.0 m` in native `EPSG:26914` (NAD83 / UTM Zone 14N, **NAVD88 meters**, `Float32`).

The collection publishes two Cloud-Optimized GeoTIFFs:

- **`usgs-cameron-lidar-dem.tif`** (`roles: ["data"]`): Exact Float32 bare-earth ground elevation in NAVD88 meters (`ZSTD` level 15, `PREDICTOR=3`, `512×512` tiles, `AVERAGE` internal overviews, `nodata = -9999.0`).
- **`usgs-cameron-lidar-dem-hillshade.tif`** (`roles: ["visual"]`): Pre-rendered 8-bit RGBA multidirectional hillshade (`8×` vertical exaggeration tailored to flat Rio Grande delta topography) blended with coastal hypsometric elevation tint in `EPSG:3857` (`WEBP Q88`, `512×512` tiles, `LANCZOS` overviews) for instant interactive web rendering.

## Quick Start

Inspect metadata directly over HTTP range requests:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/usgs-cameron-lidar-dem.tif
```

Sample bare-earth elevation at Starbase, South Padre Island, or Brownsville in Python with `rasterio`:

```python
import rasterio
from pyproj import Transformer

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/usgs-cameron-lidar-dem.tif"
lon, lat = -97.1573, 25.9973  # Starbase / Boca Chica
with rasterio.open(url) as src:
    x, y = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True).transform(lon, lat)
    elev_m = float(next(src.sample([(x, y)]))[0])
    print(f"Elevation: {elev_m:.2f} m ({elev_m * 3.28084:.1f} ft NAVD88)")
```

## Elevation Statistics (Cameron County)

| Metric | Value (NAVD88 m) | Value (Feet) |
| --- | ---: | ---: |
| Minimum | `-4.82 m` | `-15.8 ft` |
| 2nd Percentile | `-0.59 m` | `-1.9 ft` |
| Mean | `6.19 m` | `20.3 ft` |
| 98th Percentile | `17.57 m` | `57.6 ft` |
| Maximum | `36.93 m` | `121.2 ft` |
| Std. Dev. | `5.58 m` | `18.3 ft` |
| Valid pixels inside county | `62.20%` | — |

## Technical Specification

- **Primary DEM (`data`):** `Float32`, `15541 × 12815` px (`5.0 m`), `EPSG:26914`, `ZSTD` level 15 (`PREDICTOR=3`), `512×512` tiles, `AVERAGE` overviews `[2, 4, 8, 16, 32]`, `nodata = -9999.0`, `161.36 MB`
- **Visual Hillshade (`visual`):** `uint8` RGBA, `15709 × 13081` px (`5.56 m` Web Mercator), `EPSG:3857`, `WEBP Q88`, `512×512` tiles, `LANCZOS` overviews `[2, 4, 8, 16, 32]`, `11.5 MB`

## Suggested Uses

- Coastal storm-surge and sea-level-rise inundation modeling across South Padre Island, Port Isabel, Laguna Vista, Starbase / Boca Chica, and eastern Brownsville.
- Mapping Rio Grande delta geomorphology: abandoned meander channels (resacas), wind-tidal flats, eolian clay dunes (lomas), USIBWC flood control levees, and drainage ditches.
- Pairing with FEMA NFHL flood zones, NOAA SLOSH storm-surge COGs, and USA Structures building footprints for flood-depth exposure analysis.

## Application Limitations & Inappropriate Uses

- Resampled from 1m native LiDAR to a 5m countywide mosaic for fast cloud streaming; not a substitute for site-specific engineering surveys, FEMA Elevation Certificates (EC), or 1m hydraulic culvert design.
- Bare-earth classification removes buildings, towers, vegetation, and bridge decks.

## Known Biases, Caveats & Data Preparation

- Built from 43 `TX_LowerRioGrande_D22` tiles (published 2024-09-24, covering 89.6% of Cameron County including the entire coast, Brownsville, Harlingen, SPI, and Starbase) layered on top of 48 `TX_South_B8_2018` tiles covering the remaining western agricultural boundary.
- Elevations are quantized to `1/128 m` (`7.8 mm`, well below USGS QL2 LiDAR vertical RMSE of ~100 mm) before lossless `ZSTD` level 15 (`PREDICTOR=3`) compression to achieve compact cloud-streaming file size while maintaining standard IEEE-754 `Float32` compatibility.
- Clipped cleanly to the official U.S. Census Cameron County boundary (`FIPS 48061`) with `nodata = -9999.0`.

## Official References & Provenance

- **Authoritative source:** [USGS 3D Elevation Program (3DEP)](https://www.usgs.gov/3d-elevation-program) via [The National Map Access API](https://tnmaccess.nationalmap.gov/)
- **Producer:** U.S. Geological Survey (USGS)
- **License:** `CC0-1.0` Universal Public Domain
- **Dry-land hypsometry note:** ~17.5% of valid pixels are `< 0 m` NAVD88 (1st percentile `-0.59 m`), reflecting hydro-flattened Laguna Madre/resaca water surfaces and excavation pits; mask open water or filter `elevation > 0` (or `> 0.159 m` MHHW) when computing dry-land elevation statistics.
