# AGENTS.md — NOAA NHC SLOSH Hurricane Storm Surge Inundation v4 (Cameron County)

~10-meter 3-band hurricane storm-surge inundation depth COG (Band 1: Category 1, Band 2: Category 3, Band 3: Category 5 MOM HIGH tide, June 2026 v4 release) plus an `EPSG:3857` 1-band paletted Category 5 visual COG (`nodata=0`) for Cameron County, Texas (FIPS `48061`).

## Direct Endpoints

- **Primary 3-Band Data COG (`data`):** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/noaa-slosh-storm-surge.tif`
- **Category 5 Visual COG (`visual`):** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/noaa-slosh-storm-surge-visual.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/collection.json`

## CRS, Bands & Value Conventions

- **Data CRS:** `EPSG:4269` (NAD83 geographic, `~10 m` / `8.983e-5 deg` pixels, `8605 × 6408` px)
- **Bands:** `1 = cat1_surge_ft` (1–7 ft), `2 = cat3_surge_ft` (1–14 ft), `3 = cat5_surge_ft` (1–21 ft, where `21` = >20 ft above ground)
- **Data type & nodata:** `uint8`, `nodata = 255` (dry / not inundated / outside Cameron County)
- **Compression:** `ZSTD` level 19 (`PREDICTOR=2`), `512×512` tiles, `NEAREST` internal overviews `[2, 4, 8, 16, 32]` (converted from upstream LERC GeoTIFF for universal compatibility).

## Runnable Recipes

### Inspect over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/noaa-slosh-storm-surge.tif
```

### Sample Cat 1 / Cat 3 / Cat 5 inundation in one call with `rasterio`

```python
import rasterio

url = "https://data.source.coop/isaaccorley/956maps/imagery-and-elevation/noaa-slosh-storm-surge/noaa-slosh-storm-surge.tif"
points = [(-97.164, 26.074), (-97.157, 25.997), (-97.374, 25.963)]  # SPI, Starbase, Rio Grande LNG
with rasterio.open(url) as src:
    for pt, vals in zip(points, src.sample(points)):
        print(pt, "Cat1/3/5 ft:", [int(v) for v in vals])
```
