# TxDOT Designated Hurricane Evacuation Routes (Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-cameron-evacuation-routes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official Texas Department of Transportation (TxDOT) designated hurricane evacuation corridors serving Cameron County, South Padre Island, Port Isabel, Brownsville, and Harlingen (SH 100, I-69E/US 77, I-2/US 83).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-evacuation-routes/txdot-cameron-evacuation-routes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `RTE_RB_NM` | `VARCHAR` | 0.0% | Source attribute `RTE_RB_NM` (VARCHAR; publisher has not released a separate field definition). |
| `ROUTE_TYPE` | `VARCHAR` | 0.0% | Source attribute `ROUTE_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `MAP_LABEL` | `VARCHAR` | 0.0% | Source attribute `MAP_LABEL` (VARCHAR; publisher has not released a separate field definition). |
| `RTE_PRFX` | `VARCHAR` | 0.0% | Source attribute `RTE_PRFX` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Department of Transportation (TxDOT)
- **Upstream source:** [https://gis-txdot.opendata.arcgis.com/](https://gis-txdot.opendata.arcgis.com/)
- **License:** `other` ([Terms of Use](https://www.txdot.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
