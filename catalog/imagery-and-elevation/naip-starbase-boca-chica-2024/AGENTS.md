# AGENTS.md — USDA NAIP 2024 High-Resolution 60cm Aerial Mosaic (Starbase TX, Boca Chica & South Padre Island)

True-color 2024 USDA FSA NAIP aerial orthoimagery mosaic (`0.6 m` ground / `0.67 m` Web Mercator `EPSG:3857`, 3-band RGB `WEBP Q82` COG) built from 9 Planetary Computer 60cm NAIP tiles acquired `2024-10-14` and `2024-10-15`.

## Direct Endpoints

- **Primary RGB COG:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-starbase-boca-chica-2024/naip-starbase-boca-chica-2024.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-starbase-boca-chica-2024/collection.json`
- **Upstream STAC:** `https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip`

## CRS, Units & Grid Conventions

- **CRS:** `EPSG:3857` (WGS 84 / Pseudo-Mercator, zero reprojection for web tiles)
- **Dimensions:** `21601 × 26810` px (`0.6 m` ground / `0.67 m` Mercator)
- **Bands:** 3 `uint8` (`red`, `green`, `blue`)
- **Compression:** `WEBP` (`QUALITY=85`), `512×512` tiles, `LANCZOS` internal overviews `[2, 4, 8, 16, 32, 64]`
- **File size:** `72.7 MB`

## Runnable Recipes

### Inspect over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-starbase-boca-chica-2024/naip-starbase-boca-chica-2024.tif
```

### Extract a windowed chip around Starbase Orbital Launch Site (Mechazilla) with `rasterio`

```python
import rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/naip-starbase-boca-chica-2024/naip-starbase-boca-chica-2024.tif"
tf = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
minx, miny = tf.transform(-97.163, 25.993)
maxx, maxy = tf.transform(-97.151, 26.001)

with rasterio.open(url) as src:
    rgb = src.read([1, 2, 3], window=from_bounds(minx, miny, maxx, maxy, src.transform))
    print("RGB chip:", rgb.shape, rgb.dtype)
```
