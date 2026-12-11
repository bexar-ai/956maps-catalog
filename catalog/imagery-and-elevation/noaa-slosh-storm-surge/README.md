# NOAA NHC SLOSH Hurricane Storm Surge Inundation v4 — Cat 1, 3 & 5 (Cameron County)

**[Open in data browser](https://956maps.com/#/imagery-and-elevation/noaa-slosh-storm-surge/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for band layout, value encoding, CRS notes, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Near worst-case hurricane storm-surge inundation depth rasters for Cameron County, Texas (FIPS `48061`), extracted from the NOAA National Hurricane Center (NHC) **SLOSH Maximum of MEOWs (MOM) v4** national hazard dataset (HIGH tide initial water level, June 2026 release).

All three flagship hurricane categories (Category 1, Category 3, and Category 5) are stacked into a single compact **3-band `uint8` Cloud-Optimized GeoTIFF** (`noaa-slosh-storm-surge.tif`, `5.29 MB`, lossless `ZSTD` level 19), paired with a pre-rendered Web Mercator (`EPSG:3857`) 1-band paletted Category 5 visual COG (`noaa-slosh-storm-surge-visual.tif`, `3.21 MB`) for instant web browsing.

Each pixel encodes peak storm surge inundation height **above ground** in integer feet (`1` = 0–1 ft, `2` = 1–2 ft, ..., `20` = 19–20 ft, `21` = greater than 20 ft; `255` = dry/nodata).

## Storm Surge Bands Included

| Band | Name | Hurricane Category | Max Modeled Depth | Inundated Area (Est.) | Mean Depth |
| --- | --- | --- | ---: | ---: | ---: |
| Band 1 | `cat1_surge_ft` | Category 1 Hurricane | `7 ft` | `26,812 ac` | `2.8 ft` |
| Band 2 | `cat3_surge_ft` | Category 3 Major Hurricane | `14 ft` | `111,673 ac` | `5.1 ft` |
| Band 3 | `cat5_surge_ft` | Category 5 Hurricane | `21 ft` | `249,345 ac` | `9.9 ft` |

## Quick Start

Inspect metadata directly over HTTP range requests:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/noaa-slosh-storm-surge.tif
```

Sample modeled Category 1, 3, and 5 storm-surge depth simultaneously at Starbase or South Padre Island in Python with `rasterio`:

```python
import rasterio

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/noaa-slosh-storm-surge.tif"
lon, lat = -97.1573, 25.9973  # Starbase / Boca Chica
with rasterio.open(url) as src:
    c1, c3, c5 = next(src.sample([(lon, lat)]))
    for name, val in [("Cat 1", int(c1)), ("Cat 3", int(c3)), ("Cat 5", int(c5))]:
        label = "Dry / NoData" if val == 255 else (">20 ft" if val == 21 else f"{val-1}-{val} ft")
        print(f"{name} surge depth: {label}")
```

## Technical Specification

- **Primary Data COG (`data`):** `uint8`, 3 bands (`cat1_surge_ft`, `cat3_surge_ft`, `cat5_surge_ft`), `8605 × 6408` px (`~10 m`), `EPSG:4269`, `ZSTD` level 19 (`PREDICTOR=2`), `512×512` tiles, `NEAREST` overviews `[2, 4, 8, 16, 32]`, `nodata = 255`, `5.29 MB`
- **Visual COG (`visual`):** `uint8` 1-band Palette (`nodata = 0`), `7752 × 6430` px (`11.1 m` Web Mercator), `EPSG:3857`, `ZSTD` level 19 (`PREDICTOR=2`), `512×512` tiles, `NEAREST` overviews `[2, 4, 8, 16]`, `3.21 MB`

## Suggested Uses

- Evaluating coastal storm-surge vulnerability across South Padre Island, Port Isabel, Laguna Vista, Starbase / Boca Chica, the Brownsville Ship Channel LNG corridor, and eastern Brownsville.
- Overlaying surge depths with Cameron County parcels, USA Structures building footprints, emergency evacuation routes, and the 5m bare-earth LiDAR DEM.

## Application Limitations & Inappropriate Uses

- MOM products are **composite ensembles** of thousands of hypothetical hurricane tracks representing a near worst-case planning envelope for each category—no single hurricane will flood the entire footprint simultaneously.
- Not a real-time hurricane forecast and not a substitute for official FEMA Flood Insurance Rate Maps (FIRMs), local emergency management evacuation orders, or site-specific coastal engineering studies.

## Official References & Provenance

- **Authoritative source:** [NOAA NHC National Storm Surge Hazard Maps (v4)](https://www.nhc.noaa.gov/surge/nationalsurge/)
- **Producer:** NOAA National Weather Service / National Hurricane Center Storm Surge Unit
- **License:** `CC0-1.0` (U.S. Federal Public Domain, 17 U.S.C. § 105)

## Technical Notes

- **Band color interpretation:** The 3-band scientific depth COG (`noaa-slosh-storm-surge.tif`) uses `MINISBLACK` (`gray`/`undefined`) color interpretation so GIS clients do not misrender depth bands as RGB.
- **Pixel spacing in `EPSG:4269`:** Geographic square-degree pixels (`8.983e-5°`) correspond to approximately `10.0 m` N–S by `9.0 m` E–W at `26°N` latitude.

