# USDA NAIP 2024 High-Resolution 60cm Aerial Mosaic (Starbase TX, Boca Chica & South Padre Island)

**[Open in data browser](https://956maps.com/#/imagery-and-elevation/naip-starbase-boca-chica-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS/resolution details, band layout, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Full native **60-centimeter (`0.6 m` ground / `0.67 m` Web Mercator)** true-color aerial orthoimagery mosaic covering the iconic coastal aerospace and maritime corridor of eastern Cameron County: **Starbase TX** (SpaceX Orbital Launch Pads A & B, Mechazilla tower, Starfactory, MegaBays, Massey's test corridor), **Boca Chica Beach** & Rio Grande mouth, **Brazos Santiago Pass**, **Texas LNG**, **Port Isabel**, the **Queen Isabella Causeway**, and **southern South Padre Island** (Isla Blanca Park and beach resort corridor).

Built from **9 USDA FSA NAIP 2024 tiles** acquired **October 14–15, 2024** — literally 1–2 days after Starship Flight 5's historic first Super Heavy booster catch on October 13, 2024. Encoded as a compact 3-band RGB `WEBP` (quality 82) Cloud-Optimized GeoTIFF in `EPSG:3857` with `512×512` internal tiles and a full `LANCZOS` overview pyramid.

## Quick Start

Inspect metadata directly over HTTP range requests:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-starbase-boca-chica-2024/naip-starbase-boca-chica-2024.tif
```

Stream an aerial chip around Starbase Orbital Launch Site (Mechazilla) in Python with `rasterio`:

```python
import rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-starbase-boca-chica-2024/naip-starbase-boca-chica-2024.tif"
tf = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
minx, miny = tf.transform(-97.163, 25.993)
maxx, maxy = tf.transform(-97.151, 26.001)

with rasterio.open(url) as src:
    win = from_bounds(minx, miny, maxx, maxy, src.transform)
    rgb = src.read([1, 2, 3], window=win)
    print("Chip shape (C, H, W):", rgb.shape)
```

## Technical Specification

- **Format:** Cloud-Optimized GeoTIFF (`image/tiff; application=geotiff; profile=cloud-optimized`)
- **Acquisition dates:** `2024-10-14` – `2024-10-15` (9 USDA FSA NAIP 60cm tiles — 1–2 days after Starship Flight 5!)
- **Dimensions:** `21601 × 26810` pixels (`0.6 m` ground / `0.67 m` Web Mercator)
- **CRS:** `EPSG:3857` (WGS 84 / Pseudo-Mercator — zero client reprojection in web maps)
- **Bands:** 3 (`Red`, `Green`, `Blue`; `uint8`)
- **Compression & tiling:** `WEBP` (`QUALITY=85`), `512×512` internal tiles, `LANCZOS` internal overviews `[2, 4, 8, 16, 32, 64]`
- **File size:** `72.7 MB`

## Suggested Uses

- Inspecting razor-sharp 60cm aerospace, maritime, and coastal infrastructure at Starbase TX, Brazos Santiago Pass, Port Isabel, and southern South Padre Island.
- Overlaying Starbase municipal boundaries, FAA Digital Obstacle File towers (Mechazilla, MegaBay), USFWS Piping Plover Critical Habitat, and NOAA SLOSH storm-surge zones.
- Extracting sub-meter RGB training chips for remote-sensing computer vision, coastal shoreline monitoring, and infrastructure change detection.

## Application Limitations & Inappropriate Uses

- Encoded as 8-bit RGB WEBP (Q82) without the 4th Near-Infrared (NIR) band for fast web streaming; for raw 4-band RGB+NIR radiometric indices, retrieve the source Planetary Computer NAIP COGs.
- Represents a single October 14–15, 2024 snapshot; rapid ongoing construction at Starbase TX and the Brownsville Ship Channel means newer structures will post-date this acquisition.

## Known Biases, Caveats & Data Preparation

- Clipped to the coastal corridor `[-97.265, 25.950, -97.135, 26.095]` from 9 native 60cm NAIP tiles acquired `2024-10-14` and `2024-10-15`.
- Coverage is 100% opaque across the full Starbase / Boca Chica / southern SPI bounding rectangle, so the redundant opaque alpha band was dropped to reduce file size.

## Official References & Provenance

- **Authoritative source:** [Microsoft Planetary Computer — USDA NAIP STAC](https://planetarycomputer.microsoft.com/dataset/naip) and [TxGIO DataHub — 2024 Texas NAIP Imagery](https://data.geographic.texas.gov/collection/?c=7e795b90-d89d-42a0-8bc9-4a7ef9b99e93)
- **Producer:** USDA Farm Service Agency (FSA)
- **License:** `CC0-1.0` Universal (U.S. Federal Public Domain, 17 U.S.C. § 105)
