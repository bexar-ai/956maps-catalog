# AGENTS.md — USDA NASS Cropland Data Layer 2024 (Cameron County)

30-meter thematic crop and land-cover raster for Cameron County, Texas (FIPS `48061`, 2024 growing season) in native `EPSG:5070` (`uint8`, `nodata = 0`) with embedded USDA CDL color table and 32 observed classes.

## Direct Endpoints

- **Primary COG:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usda-cropland-2024/usda-cropland-2024.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usda-cropland-2024/collection.json`
- **Upstream API:** `https://nassgeodata.gmu.edu/axis2/services/CDLService/GetCDLFile?year=2024&fips=48061`

## CRS, Units & Grid Conventions

- **CRS:** `EPSG:5070` (NAD83 / Conus Albers, meters)
- **Resolution:** `30.0 m × 30.0 m` (`2411 × 2096` px, `53.64%` valid pixels inside Cameron County)
- **Data type:** `uint8`, 1 band (`cropland_class`), `nodata = 0`
- **Resampling rule:** Always use `NEAREST` when reprojecting or downsampling categorical class codes.
- **Compression:** `ZSTD` (level 19) (`PREDICTOR=2`), `512×512` tiles, `NEAREST` internal overviews `[2, 4, 8]`

## Key Class Codes (Cameron County 2024)

- `176`: Grass/Pasture | `4`: Sorghum | `195`: Herbaceous Wetlands | `152`: Shrubland | `2`: Cotton
- `111`: Open Water | `122`/`121`/`123`/`124`: Developed (Low / Open / Medium / High) | `61`: Fallow/Idle Cropland | `1`: Corn | `72`/`212`: Citrus / Oranges

Full class dictionary with hex color hints is stored in `collection.json` under `assets.data["classification:classes"]`.

## Runnable Recipes

### Inspect COG over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usda-cropland-2024/usda-cropland-2024.tif
```

### Compute crop acreage inside a WGS84 bounding box with `rioxarray`

```python
import numpy as np
import rioxarray

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usda-cropland-2024/usda-cropland-2024.tif"
da = rioxarray.open_rasterio(url, masked=True).squeeze("band", drop=True)
sub = da.rio.clip_box(minx=-97.70, miny=26.05, maxx=-97.45, maxy=26.25, crs="EPSG:4326")
vals, counts = np.unique(sub.values[~np.isnan(sub.values)].astype(int), return_counts=True)
for v, c in sorted(zip(vals, counts), key=lambda x: -x[1])[:8]:
    print(f"CDL {v:3d}: {c * 900 / 4046.856:,.1f} ac")
```
