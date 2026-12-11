# US Census TIGERweb 2020 Census Blocks (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/census-tiger-cameron-blocks/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official US Census Bureau 2020 Census Block polygons (9,802 blocks) for Cameron County, Texas (FIPS 48061). Provides exact 15-digit GEOID join keys for LEHD LODES8 workplace and residence employment microdata.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/census-tiger-cameron-blocks/census-tiger-cameron-blocks.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OID` | `VARCHAR` | 0.0% | Source attribute `OID` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `TRACT` | `VARCHAR` | 0.0% | Source attribute `TRACT` (VARCHAR; publisher has not released a separate field definition). |
| `BLKGRP` | `VARCHAR` | 0.0% | Source attribute `BLKGRP` (VARCHAR; publisher has not released a separate field definition). |
| `BLOCK` | `VARCHAR` | 0.0% | Source attribute `BLOCK` (VARCHAR; publisher has not released a separate field definition). |
| `SUFFIX` | `INTEGER` | 100.0% | Source attribute `SUFFIX` (INTEGER; publisher has not released a separate field definition). |
| `GEOID` | `VARCHAR` | 0.0% | Source attribute `GEOID` (VARCHAR; publisher has not released a separate field definition). |
| `LWBLKTYP` | `VARCHAR` | 0.0% | Source attribute `LWBLKTYP` (VARCHAR; publisher has not released a separate field definition). |
| `UR` | `VARCHAR` | 0.0% | Source attribute `UR` (VARCHAR; publisher has not released a separate field definition). |
| `AREAWATER` | `INTEGER` | 0.0% | Source attribute `AREAWATER` (INTEGER; publisher has not released a separate field definition). |
| `AREALAND` | `INTEGER` | 0.0% | Source attribute `AREALAND` (INTEGER; publisher has not released a separate field definition). |
| `MTFCC` | `VARCHAR` | 0.0% | Source attribute `MTFCC` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `BASENAME` | `VARCHAR` | 0.0% | Source attribute `BASENAME` (VARCHAR; publisher has not released a separate field definition). |
| `LSADC` | `VARCHAR` | 0.0% | Source attribute `LSADC` (VARCHAR; publisher has not released a separate field definition). |
| `FUNCSTAT` | `VARCHAR` | 0.0% | Source attribute `FUNCSTAT` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLON` | `VARCHAR` | 0.0% | Source attribute `CENTLON` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLAT` | `VARCHAR` | 0.0% | Source attribute `CENTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `INTPTLON` | `VARCHAR` | 0.0% | Source attribute `INTPTLON` (VARCHAR; publisher has not released a separate field definition). |
| `INTPTLAT` | `VARCHAR` | 0.0% | Source attribute `INTPTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `HU100` | `INTEGER` | 0.0% | Source attribute `HU100` (INTEGER; publisher has not released a separate field definition). |
| `POP100` | `INTEGER` | 0.0% | Source attribute `POP100` (INTEGER; publisher has not released a separate field definition). |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Census Bureau
- **Upstream source:** [https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html](https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
