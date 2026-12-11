# USDA NASS Cropland Data Layer 2024 (Cameron County)

**[Open in data browser](https://956maps.com/#/imagery-and-elevation/usda-cropland-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, complete class codes, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Annual 30-meter crop-specific and land-cover classification raster covering Cameron County, Texas (FIPS `48061`) for the 2024 growing season. Produced by the USDA National Agricultural Statistics Service (NASS) using Landsat, Sentinel-2, and Resourcesat-2 imagery trained on FSA Common Land Unit agricultural ground truth and NLCD non-agricultural land cover.

This mirror converts the Cameron County CropScape GeoTIFF into a lossless Cloud-Optimized GeoTIFF (`ZSTD` (level 19), `PREDICTOR=2`, `512×512` tiles, `NEAREST` internal overviews) with explicit `nodata = 0` outside the county boundary, embedded band statistics, and the preserved USDA CDL color table.

## Quick Start

Inspect metadata directly over HTTP range requests without downloading the full file:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usda-cropland-2024/usda-cropland-2024.tif
```

Read a windowed subset or compute land-cover shares in Python with `rasterio`:

```python
import numpy as np
import rasterio

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usda-cropland-2024/usda-cropland-2024.tif"
with rasterio.open(url) as src:
    arr = src.read(1)
    vals, counts = np.unique(arr[arr != src.nodata], return_counts=True)
    for v, c in sorted(zip(vals, counts), key=lambda x: -x[1])[:10]:
        print(f"CDL {v:3d}: {c * 900 / 4046.856:,.1f} acres")
```

## Dominant Land Cover & Crop Classes (2024)

All 32 observed classes and RGB color hints are encoded in `collection.json` (`classification:classes`). Top classes across Cameron County:

| Value | Class | Area (Acres) | Share | Palette Hex |
| --- | --- | ---: | ---: | --- |
| `176` | Grass/Pasture | 95,487.4 | 15.84% | `#E8FFBE` |
| `4` | Sorghum | 90,532.9 | 15.02% | `#FF9E0A` |
| `195` | Herbaceous Wetlands | 90,083.5 | 14.94% | `#7DB0B0` |
| `152` | Shrubland | 71,967.9 | 11.94% | `#C5D59E` |
| `2` | Cotton | 44,533.0 | 7.39% | `#FF2525` |
| `111` | Open Water | 34,633.3 | 5.74% | `#4A6FA2` |
| `122` | Developed/Low Intensity | 32,030.0 | 5.31% | `#9A9A9A` |
| `121` | Developed/Open Space | 30,960.0 | 5.14% | `#9A9A9A` |
| `123` | Developed/Medium Intensity | 26,682.3 | 4.43% | `#9A9A9A` |
| `61` | Fallow/Idle Cropland | 23,634.1 | 3.92% | `#BEBE77` |
| `131` | Barren | 11,632.8 | 1.93% | `#CCBEA2` |
| `124` | Developed/High Intensity | 9,635.7 | 1.60% | `#9A9A9A` |
| `143` | Mixed Forest | 7,703.1 | 1.28% | `#92CC92` |
| `1` | Corn | 7,293.9 | 1.21% | `#FFD200` |
| `142` | Evergreen Forest | 6,592.5 | 1.09% | `#92CC92` |
| `57` | Herbs | 4,940.9 | 0.82% | `#7DD2FF` |
| `141` | Deciduous Forest | 3,896.1 | 0.65% | `#92CC92` |
| `37` | Other Hay/Non Alfalfa | 3,639.0 | 0.60% | `#A4F18B` |

## Technical Specification

- **Format:** Cloud-Optimized GeoTIFF (`image/tiff; application=geotiff; profile=cloud-optimized`)
- **Dimensions:** `2411 × 2096` pixels (`30 m × 30 m`)
- **CRS:** `EPSG:5070` (NAD83 / Conus Albers, meters)
- **Data type:** `uint8` (1 band, `nodata = 0`, embedded palette)
- **Compression & tiling:** `ZSTD` (level 19) (`PREDICTOR=2`), `512×512` tiles, internal `NEAREST` overviews `[2, 4, 8]`
- **File size:** `1.16 MB`

## Suggested Uses

- Mapping Rio Grande Valley row-crop agriculture (sorghum, cotton, corn, onions, citrus, sugarcane) across irrigated Cameron County farmland.
- Quantifying coastal herbaceous wetlands, Tamaulipan shrubland, and Laguna Madre open water versus urban development in Brownsville, Harlingen, San Benito, and South Padre Island.
- Overlaying 30m land cover with FEMA floodplains, SSURGO soils, irrigation districts, and parcel boundaries.

## Application Limitations & Inappropriate Uses

- Intended for county- and watershed-scale agricultural and land-cover analysis at 30m resolution; do not use individual pixels for parcel-level legal land-use determinations or tax appraisal valuation.
- Non-agricultural classes (Developed/Open Space through High Intensity, Forests, Shrubland, Wetlands) are inherited from NLCD and do not substitute for local municipal zoning.

## Known Biases, Caveats & Data Preparation

- Stored in native `EPSG:5070` (NAD83 / Conus Albers, meters) to preserve exact 30m pixel alignment with zero resampling artifacts.
- Pixel value `0` (rectangular collar outside Cameron County) is flagged as `nodata` so web maps and GIS tools render outside-county pixels transparently.
- Always use `NEAREST` resampling when warping or downsampling categorical class codes; bilinear or cubic resampling creates invalid intermediate class values.

## Official References & Provenance

- **Authoritative source:** [USDA NASS Cropland Data Layer](https://www.nass.usda.gov/Research_and_Science/Cropland/SARS1a.php) via [CropScape Web Service](https://nassgeodata.gmu.edu/axis2/services/CDLService/GetCDLFile?year=2024&fips=48061)
- **Producer:** USDA National Agricultural Statistics Service (NASS)
- **License:** `CC0-1.0` (U.S. Federal Public Domain, 17 U.S.C. § 105)
