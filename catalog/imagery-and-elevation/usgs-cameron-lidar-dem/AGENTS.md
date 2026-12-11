# AGENTS.md — USGS 3DEP Coastal LiDAR Bare-Earth DEM (Cameron County, 5m)

Countywide 5-meter bare-earth LiDAR DEM for Cameron County, Texas (`EPSG:26914`, `Float32`, NAVD88 meters) mosaicked from 91 USGS 3DEP 1m S3 tiles (`TX_LowerRioGrande_D22` prioritized over `TX_South_B8_2018`), plus an `EPSG:3857` coastal hypsometric shaded-relief visual COG.

## Direct Endpoints

- **Primary Float32 DEM COG:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/usgs-cameron-lidar-dem.tif`
- **Visual Hillshade COG:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/usgs-cameron-lidar-dem-hillshade.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/collection.json`

## CRS, Units & Grid Conventions

- **Primary DEM CRS:** `EPSG:26914` (NAD83 / UTM Zone 14N, meters)
- **Horizontal resolution:** `5.0 m × 5.0 m` (`15541 × 12815` px)
- **Vertical units:** **NAVD88 meters** (`Float32`, `nodata = -9999.0`, `1/128 m` precision). Multiply by `3.28084` for feet.
- **Range:** `-4.82 m` to `36.93 m` (mean `6.19 m`, p02 `-0.59 m`, p98 `17.57 m`)
- **Compression:** `ZSTD` level 15 (`PREDICTOR=3`), `512×512` tiles, `AVERAGE` internal overviews `[2, 4, 8, 16, 32]`
- **Visual COG:** `EPSG:3857` 4-band RGBA `WEBP Q88`, `512×512` tiles, `LANCZOS` overviews `[2, 4, 8, 16, 32]`

## Runnable Recipes

### Inspect COG over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/usgs-cameron-lidar-dem.tif
```

### Extract a coastal elevation patch around Starbase & Boca Chica with `rioxarray`

```python
import numpy as np
import rioxarray

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/usgs-cameron-lidar-dem/usgs-cameron-lidar-dem.tif"
da = rioxarray.open_rasterio(url, masked=True).squeeze("band", drop=True)
sub = da.rio.clip_box(minx=-97.25, miny=25.95, maxx=-97.14, maxy=26.07, crs="EPSG:4326")
print("Min/Median/Max elev (m NAVD88):", float(sub.min()), float(sub.median()), float(sub.max()))
```
