# AGENTS.md — USDA NAIP 2024 Aerial Imagery Mosaic (Cameron County)

True-color 2024 USDA FSA NAIP aerial orthoimagery mosaic (`2.4 m` ground / `2.7 m` Web Mercator `EPSG:3857`, 4-band RGBA `WEBP Q85` COG) built from 93 Planetary Computer 60cm NAIP tiles acquired `2024-10-14` and `2024-10-15`.

## Direct Endpoints

- **Primary RGBA COG:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-cameron-2024/naip-cameron-2024.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-cameron-2024/collection.json`
- **Upstream STAC:** `https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip`

## CRS, Units & Grid Conventions

- **CRS:** `EPSG:3857` (WGS 84 / Pseudo-Mercator, zero reprojection for web tiles)
- **Dimensions:** `31870 × 26437` px (`2.4 m` ground / `2.7 m` Mercator)
- **Bands:** 4 `uint8` (`red`, `green`, `blue`, `alpha`)
- **Compression:** `WEBP` (`QUALITY=85`), `512×512` tiles, `LANCZOS` internal overviews `[2, 4, 8, 16, 32, 64]`
- **File size:** `109.1 MB`

## Runnable Recipes

### Inspect over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-cameron-2024/naip-cameron-2024.tif
```

### Extract a windowed chip around Downtown Brownsville with `rasterio`

```python
import rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-cameron-2024/naip-cameron-2024.tif"
tf = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
minx, miny = tf.transform(-97.515, 25.895)
maxx, maxy = tf.transform(-97.485, 25.92)

with rasterio.open(url) as src:
    rgb = src.read([1, 2, 3], window=from_bounds(minx, miny, maxx, maxy, src.transform))
    print("RGB chip:", rgb.shape, rgb.dtype)
```
