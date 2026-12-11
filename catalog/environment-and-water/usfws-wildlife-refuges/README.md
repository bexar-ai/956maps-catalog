# USFWS National Wildlife Refuges — Laguna Atascosa & Lower Rio Grande Valley NWR

**[Open in data browser](https://956maps.com/#/environment-and-water/usfws-wildlife-refuges/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Authoritative USFWS National Wildlife Refuge ownership and conservation easement polygons in Cameron County, covering Laguna Atascosa National Wildlife Refuge (primary U.S. refuge for the endangered Ocelot) and Lower Rio Grande Valley National Wildlife Refuge (spanning Boca Chica and the Rio Grande wildlife corridor).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-wildlife-refuges/usfws-wildlife-refuges.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `CMPXNAME` | `VARCHAR` | 0.0% | Source attribute `CMPXNAME` (VARCHAR; publisher has not released a separate field definition). |
| `DIVNAME` | `INTEGER` | 100.0% | Source attribute `DIVNAME` (INTEGER; publisher has not released a separate field definition). |
| `UNITNAME` | `INTEGER` | 100.0% | Source attribute `UNITNAME` (INTEGER; publisher has not released a separate field definition). |
| `ORGCODE` | `BIGINT` | 0.0% | Source attribute `ORGCODE` (BIGINT; publisher has not released a separate field definition). |
| `MGMTCODE` | `BIGINT` | 0.0% | Source attribute `MGMTCODE` (BIGINT; publisher has not released a separate field definition). |
| `LIT` | `VARCHAR` | 0.0% | Source attribute `LIT` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `BIGINT` | 0.0% | Source attribute `STATUS` (BIGINT; publisher has not released a separate field definition). |
| `INTTYPE1` | `VARCHAR` | 0.0% | Source attribute `INTTYPE1` (VARCHAR; publisher has not released a separate field definition). |
| `INTTYPE2` | `VARCHAR` | 0.0% | Source attribute `INTTYPE2` (VARCHAR; publisher has not released a separate field definition). |
| `RSL_TYPE` | `VARCHAR` | 0.0% | Source attribute `RSL_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `FWSREGION` | `VARCHAR` | 0.0% | Source attribute `FWSREGION` (VARCHAR; publisher has not released a separate field definition). |
| `ORGNAME` | `VARCHAR` | 0.0% | Source attribute `ORGNAME` (VARCHAR; publisher has not released a separate field definition). |
| `SUM_GISACRES` | `DOUBLE` | 0.0% | Source attribute `SUM_GISACRES` (DOUBLE; publisher has not released a separate field definition). |
| `SUM_DOCACRES` | `DOUBLE` | 0.0% | Source attribute `SUM_DOCACRES` (DOUBLE; publisher has not released a separate field definition). |
| `CostCenter` | `VARCHAR` | 0.0% | Source attribute `CostCenter` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Fish and Wildlife Service (USFWS National Realty)
- **Upstream source:** [https://www.fws.gov/refuge/laguna-atascosa](https://www.fws.gov/refuge/laguna-atascosa)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 5
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
