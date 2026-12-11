# USFWS Coastal Barrier Resources System (CBRS) — Boca Chica & South Padre Island

**[Open in data browser](https://956maps.com/#/environment-and-water/usfws-cbrs-units/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USFWS Coastal Barrier Resources System (CBRS) System Units and Otherwise Protected Areas (OPAs) in Cameron County (Boca Chica T12/T12P, South Padre Island T11/T11P, and Andy Bowie TX-22P), designating coastal barriers ineligible for most new federal flood insurance (NFIP) and federal development subsidies.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-cbrs-units/usfws-cbrs-units.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Unit` | `VARCHAR` | 0.0% | Source attribute `Unit` (VARCHAR; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `Unit_Type` | `VARCHAR` | 0.0% | Source attribute `Unit_Type` (VARCHAR; publisher has not released a separate field definition). |
| `Fast_Acres` | `BIGINT` | 0.0% | Source attribute `Fast_Acres` (BIGINT; publisher has not released a separate field definition). |
| `Wet_Acres` | `BIGINT` | 0.0% | Source attribute `Wet_Acres` (BIGINT; publisher has not released a separate field definition). |
| `Shore_Mile` | `DOUBLE` | 0.0% | Source attribute `Shore_Mile` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Area` | `DOUBLE` | 0.0% | Source attribute `Shape_Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Fish and Wildlife Service (USFWS CBRS)
- **Upstream source:** [https://www.fws.gov/program/coastal-barrier-resources-act](https://www.fws.gov/program/coastal-barrier-resources-act)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 5
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
