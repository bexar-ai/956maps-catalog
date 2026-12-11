# USFWS National Wetlands Inventory (NWI) — Cameron County

**[Open in data browser](https://956maps.com/#/environment-and-water/usfws-nwi-wetlands/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USFWS National Wetlands Inventory (NWI) Cowardin-classified wetland and deepwater habitat polygons across Cameron County, mapping Boca Chica wind-tidal flats, Bahia Grande estuarine wetlands, Laguna Madre, South Bay, coastal marshes, clay lomas, and inland resacas.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-nwi-wetlands/usfws-nwi-wetlands.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Shape_Length` | `DOUBLE` | 0.0% | Source attribute `Shape_Length` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Area` | `DOUBLE` | 0.0% | Source attribute `Shape_Area` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `ATTRIBUTE` | `VARCHAR` | 0.0% | Source attribute `ATTRIBUTE` (VARCHAR; publisher has not released a separate field definition). |
| `WETLAND_TYPE` | `VARCHAR` | 0.0% | Source attribute `WETLAND_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `QAQC_CODE` | `INTEGER` | 100.0% | Source attribute `QAQC_CODE` (INTEGER; publisher has not released a separate field definition). |
| `ACRES` | `DOUBLE` | 0.0% | Source attribute `ACRES` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Fish and Wildlife Service (USFWS) / USGS
- **Upstream source:** [https://www.fws.gov/program/national-wetlands-inventory](https://www.fws.gov/program/national-wetlands-inventory)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 11,453
- **PMTiles zoom range:** z8–z13
- **Mirror sync timestamp:** See `updated` in `collection.json`.
