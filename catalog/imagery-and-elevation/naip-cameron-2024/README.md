# USDA NAIP 2024 Aerial Imagery Mosaic (Cameron County)

**[Open in data browser](https://956maps.com/#/imagery-and-elevation/naip-cameron-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS/resolution details, band layout, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Countywide 2024 true-color aerial orthoimagery mosaic covering Cameron County, Texas (FIPS `48061`). Built from **93 USDA Farm Service Agency (FSA) 2024 NAIP 60cm tiles** acquired **October 14–15, 2024** — capturing Cameron County literally 1–2 days after SpaceX Starship Flight 5's historic booster catch at Starbase TX, alongside active construction at Rio Grande LNG along the Brownsville Ship Channel, South Padre Island, Port Isabel, Brownsville, Harlingen, and San Benito.

Encoded for fast interactive browser and cloud streaming as a single **4-band RGBA `WEBP` (quality 85) Cloud-Optimized GeoTIFF** in Web Mercator (`EPSG:3857`) at **2.4-meter ground resolution** (`2.70 m` Mercator pixel spacing) with `512×512` internal tiles, a complete `LANCZOS` overview pyramid, and transparent alpha outside the county boundary. For full native 60cm detail around Mechazilla, Starship launch pads, Boca Chica, and South Padre Island, see the companion `naip-starbase-boca-chica-2024` collection.

## Quick Start

Inspect metadata directly over HTTP range requests:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-cameron-2024/naip-cameron-2024.tif
```

Stream an aerial chip around Downtown Brownsville in Python with `rasterio`:

```python
import rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-cameron-2024/naip-cameron-2024.tif"
tf = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
minx, miny = tf.transform(-97.515, 25.895)
maxx, maxy = tf.transform(-97.485, 25.92)

with rasterio.open(url) as src:
    win = from_bounds(minx, miny, maxx, maxy, src.transform)
    rgb = src.read([1, 2, 3], window=win)
    print("Chip shape (C, H, W):", rgb.shape)
```

## Technical Specification

- **Format:** Cloud-Optimized GeoTIFF (`image/tiff; application=geotiff; profile=cloud-optimized`)
- **Acquisition dates:** `2024-10-14` – `2024-10-15` (93 USDA FSA NAIP 60cm tiles — 1–2 days after Starship Flight 5!)
- **Dimensions:** `31870 × 26437` pixels (`2.4 m` ground / `2.7 m` Web Mercator)
- **CRS:** `EPSG:3857` (WGS 84 / Pseudo-Mercator — zero client reprojection in web maps)
- **Bands:** 4 (`Red`, `Green`, `Blue`, `Alpha`; `uint8`)
- **Compression & tiling:** `WEBP` (`QUALITY=85`), `512×512` internal tiles, `LANCZOS` internal overviews `[2, 4, 8, 16, 32, 64]`
- **File size:** `109.1 MB`

## Suggested Uses

- High-clarity 2024 visual basemap for inspecting urban expansion, agricultural fields, resacas, coastal barrier dunes, and port/LNG infrastructure across Cameron County.
- Overlaying parcels, zoning, FEMA flood zones, NOAA SLOSH storm surge, and building footprints against October 2024 aerial photography.
- Extracting lightweight neighborhood chips over HTTP Range requests for computer vision and civic mapping.

## Application Limitations & Inappropriate Uses

- Resampled from 60cm native USDA NAIP to 2.4m ground resolution with lossy RGB WEBP compression (Q85) and without the 4th Near-Infrared (NIR) band so the entire county streams smoothly in a browser; see `naip-starbase-boca-chica-2024` for 60cm coastal detail or fetch source Planetary Computer NAIP tiles for raw 4-band RGB+NIR NDVI analysis.
- Not a legal cadastral survey; horizontal positional accuracy reflects USDA NAIP orthorectification standards (±4m at 95% confidence).

## Known Biases, Caveats & Data Preparation

- Built from 93 leaf-on 2024 USDA FSA NAIP tiles (`2024-10-14` – `2024-10-15`) clipped cleanly to the official U.S. Census Cameron County boundary with an embedded Alpha mask (band 4).
- Open Gulf water east of the barrier shoreline is outside NAIP tile footprints and rendered transparent via the alpha band.

## Official References & Provenance

- **Authoritative source:** [Microsoft Planetary Computer — USDA NAIP STAC](https://planetarycomputer.microsoft.com/dataset/naip) and [TxGIO DataHub — 2024 Texas NAIP Imagery](https://data.geographic.texas.gov/collection/?c=7e795b90-d89d-42a0-8bc9-4a7ef9b99e93)
- **Producer:** USDA Farm Service Agency (FSA)
- **License:** `CC0-1.0` Universal (U.S. Federal Public Domain, 17 U.S.C. § 105)
- Pure-black `(0, 0, 0)` no-imagery void pixels (~48.0 km² in NE South Padre Island / Laguna Madre) are masked to transparent (`alpha = 0`), with STAC `valid_percent` accurately reflecting active alpha coverage (`65.41%`).
