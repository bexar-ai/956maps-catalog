# US Census TIGERweb Census Designated Places (CDPs — Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/census-tiger-cameron-cdps/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official US Census Bureau Census Designated Places (CDPs) in Cameron County, Texas, covering unincorporated communities including Laguna Heights, Olmito, Cameron Park, Laureles, Lozano, Encantada-Ranchito-El Calaboz, South Point, Tierra Bonita, Santa Maria, Bluetown, and Green Valley Farms.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/census-tiger-cameron-cdps/census-tiger-cameron-cdps.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `AREALAND` | `INTEGER` | 0.0% | Source attribute `AREALAND` (INTEGER; publisher has not released a separate field definition). |
| `AREAWATER` | `INTEGER` | 0.0% | Source attribute `AREAWATER` (INTEGER; publisher has not released a separate field definition). |
| `BASENAME` | `VARCHAR` | 0.0% | Source attribute `BASENAME` (VARCHAR; publisher has not released a separate field definition). |
| `CBSAPCI` | `VARCHAR` | 0.0% | Source attribute `CBSAPCI` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLAT` | `VARCHAR` | 0.0% | Source attribute `CENTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLON` | `VARCHAR` | 0.0% | Source attribute `CENTLON` (VARCHAR; publisher has not released a separate field definition). |
| `FUNCSTAT` | `VARCHAR` | 0.0% | Source attribute `FUNCSTAT` (VARCHAR; publisher has not released a separate field definition). |
| `GEOID` | `VARCHAR` | 0.0% | Source attribute `GEOID` (VARCHAR; publisher has not released a separate field definition). |
| `INTPTLAT` | `VARCHAR` | 0.0% | Source attribute `INTPTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `INTPTLON` | `VARCHAR` | 0.0% | Source attribute `INTPTLON` (VARCHAR; publisher has not released a separate field definition). |
| `LSADC` | `VARCHAR` | 0.0% | Source attribute `LSADC` (VARCHAR; publisher has not released a separate field definition). |
| `MTFCC` | `VARCHAR` | 0.0% | Source attribute `MTFCC` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `NECTAPCI` | `VARCHAR` | 0.0% | Source attribute `NECTAPCI` (VARCHAR; publisher has not released a separate field definition). |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `OID` | `VARCHAR` | 0.0% | Source attribute `OID` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE` | `VARCHAR` | 0.0% | Source attribute `PLACE` (VARCHAR; publisher has not released a separate field definition). |
| `PLACECC` | `VARCHAR` | 0.0% | Source attribute `PLACECC` (VARCHAR; publisher has not released a separate field definition). |
| `PLACENS` | `VARCHAR` | 0.0% | Source attribute `PLACENS` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `DISP_CLR` | `INTEGER` | 0.0% | Source attribute `DISP_CLR` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Census Bureau
- **Upstream source:** [https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html](https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
