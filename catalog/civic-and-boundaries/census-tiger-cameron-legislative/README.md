# US Congressional (119th), Texas Senate & Texas House Districts (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/census-tiger-cameron-legislative/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official US Census TIGERweb federal and state legislative district boundaries intersecting Cameron County, Texas, covering US Congressional District 34, Texas Senate District 27, and Texas House Districts 37 and 38.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/census-tiger-cameron-legislative/census-tiger-cameron-legislative.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `GEOID` | `VARCHAR` | 0.0% | Source attribute `GEOID` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `BASENAME` | `VARCHAR` | 0.0% | Source attribute `BASENAME` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `AREALAND` | `BIGINT` | 0.0% | Source attribute `AREALAND` (BIGINT; publisher has not released a separate field definition). |
| `AREAWATER` | `BIGINT` | 0.0% | Source attribute `AREAWATER` (BIGINT; publisher has not released a separate field definition). |
| `CENTLAT` | `VARCHAR` | 0.0% | Source attribute `CENTLAT` (VARCHAR; publisher has not released a separate field definition). |
| `CENTLON` | `VARCHAR` | 0.0% | Source attribute `CENTLON` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `chamber` | `VARCHAR` | 0.0% | Legislative chamber (us_congress_119th, tx_senate, tx_house) (source field `chamber`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Census Bureau
- **Upstream source:** [https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html](https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_restmapservice.html)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
