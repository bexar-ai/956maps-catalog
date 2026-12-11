# Brownsville PUB Resaca Management Systems & Segments

**[Open in data browser](https://956maps.com/#/environment-and-water/bpub-resaca-systems/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

240 managed resaca segments with dredging status, raw water supply source, and managing agency (M_OWNER is public district/entity name, not personal PII).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-systems/bpub-resaca-systems.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | OBJECTID_12 (source field `OBJECTID`). |
| `NAME` | `VARCHAR` | 1.67% | Resaca System Name (source field `NAME`). |
| `S_NAME` | `VARCHAR` | 92.92% | Segment Name (source field `S_NAME`). |
| `DREDGED_Q` | `VARCHAR` | 95.0% | Dredged Quantities (source field `DREDGED_Q`). |
| `NOTES` | `VARCHAR` | 98.33% | Notes (source field `NOTES`). |
| `FUNDING_S` | `VARCHAR` | 92.5% | Funding Source (source field `FUNDING_S`). |
| `PROJECTS` | `VARCHAR` | 90.42% | Projects (source field `PROJECTS`). |
| `M_OWNER` | `VARCHAR` | 31.25% | Maintenance Owner (source field `M_OWNER`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `RW_Supply` | `VARCHAR` | 59.17% | Raw Water Supplier (source field `RW_Supply`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Brownsville Public Utilities Board
- **Upstream source:** [https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Resaca_Systems_and_Segments/FeatureServer/0](https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Resaca_Systems_and_Segments/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 240
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.
