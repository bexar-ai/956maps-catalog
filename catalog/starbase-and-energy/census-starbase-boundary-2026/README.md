# City of Starbase, TX Official Census Boundary (TIGERweb BAS 2026)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/census-starbase-boundary-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official U.S. Census Bureau TIGERweb BAS 2026 incorporated municipal boundary for the City of Starbase, Texas (GEOID 4870070, PLACE 70070, FUNCSTAT A, 3,903,799 sq m / 1.51 sq mi land area at Boca Chica).

## Units & Domain Notes

`AREALAND` and `AREAWATER` are in **square meters** (divide by `2,589,988.11` for square miles or `4,046.856` for acres).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/census-starbase-boundary-2026/census-starbase-boundary-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `AREALAND` | `BIGINT` | 0.0% | Land area in square meters (`3,903,799` m² ≈ 1.51 sq mi). |
| `AREAWATER` | `BIGINT` | 0.0% | Water area in square meters. |
| `BASENAME` | `VARCHAR` | 0.0% | Source attribute `BASENAME` (VARCHAR; publisher has not released a separate field definition). |
| `CBSAPCI` | `VARCHAR` | 0.0% | Source attribute `CBSAPCI` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLAT` | `VARCHAR` | 0.0% | Source attribute `CENTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLON` | `VARCHAR` | 0.0% | Source attribute `CENTLON` (VARCHAR; publisher has not released a separate field definition). |
| `FUNCSTAT` | `VARCHAR` | 0.0% | Census functional status code (`A` = active government providing primary general-purpose functions). |
| `GEOID` | `VARCHAR` | 0.0% | U.S. Census 7-digit state+place GEOID (`4870070` for Starbase, TX). |
| `INTPTLAT` | `VARCHAR` | 0.0% | Source attribute `INTPTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `INTPTLON` | `VARCHAR` | 0.0% | Source attribute `INTPTLON` (VARCHAR; publisher has not released a separate field definition). |
| `LSADC` | `VARCHAR` | 0.0% | Source attribute `LSADC` (VARCHAR; publisher has not released a separate field definition). |
| `MTFCC` | `VARCHAR` | 0.0% | Source attribute `MTFCC` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `NECTAPCI` | `VARCHAR` | 0.0% | Source attribute `NECTAPCI` (VARCHAR; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `OID` | `VARCHAR` | 0.0% | Source attribute `OID` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE` | `VARCHAR` | 0.0% | Source attribute `PLACE` (VARCHAR; publisher has not released a separate field definition). |
| `PLACECC` | `VARCHAR` | 0.0% | Source attribute `PLACECC` (VARCHAR; publisher has not released a separate field definition). |
| `PLACENS` | `VARCHAR` | 0.0% | Source attribute `PLACENS` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `DISP_CLR` | `BIGINT` | 0.0% | Source attribute `DISP_CLR` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Census Bureau (TIGERweb BAS 2026)
- **Upstream source:** [https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer/4](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer/4)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
