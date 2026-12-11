# FEMA NFHL Base Flood Elevation (BFE) Lines (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/fema-nfhl-bfe/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FEMA National Flood Hazard Layer (NFHL) Base Flood Elevation (BFE) contour lines for Cameron County (DFIRM 48061C), indicating the computed 1%-annual-chance water surface elevation (NAVD88 feet).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/fema-nfhl-bfe/fema-nfhl-bfe.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DFIRM_ID` | `VARCHAR` | 0.0% | Source attribute `DFIRM_ID` (VARCHAR; publisher has not released a separate field definition). |
| `VERSION_ID` | `VARCHAR` | 0.0% | Source attribute `VERSION_ID` (VARCHAR; publisher has not released a separate field definition). |
| `BFE_LN_ID` | `VARCHAR` | 0.0% | Source attribute `BFE_LN_ID` (VARCHAR; publisher has not released a separate field definition). |
| `ELEV` | `BIGINT` | 0.0% | Base Flood Elevation value in `LEN_UNIT` referenced to `V_DATUM`. |
| `LEN_UNIT` | `VARCHAR` | 0.0% | Linear elevation unit (e.g., `Feet`). |
| `V_DATUM` | `VARCHAR` | 0.0% | Vertical elevation datum (e.g., `NAVD88`). |
| `SOURCE_CIT` | `VARCHAR` | 0.0% | Source attribute `SOURCE_CIT` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE.STLength()` | `DOUBLE` | 0.0% | Source attribute `SHAPE.STLength()` (DOUBLE; publisher has not released a separate field definition). |
| `GFID` | `VARCHAR` | 0.0% | Source attribute `GFID` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Federal Emergency Management Agency (FEMA)
- **Upstream source:** [https://msc.fema.gov/portal/home](https://msc.fema.gov/portal/home)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 79
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
