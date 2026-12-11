# City of Harlingen Proposed Master Thoroughfare Plan Roads

**[Open in data browser](https://956maps.com/#/transportation-and-borders/harlingen-mtp-roads/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

114 proposed thoroughfare corridors from Harlingen Master Thoroughfare Plan.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/harlingen-mtp-roads/harlingen-mtp-roads.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `FNODE_` | `BIGINT` | 0.0% | Source attribute `FNODE_` (BIGINT; publisher has not released a separate field definition). |
| `TNODE_` | `BIGINT` | 0.0% | Source attribute `TNODE_` (BIGINT; publisher has not released a separate field definition). |
| `LPOLY_` | `BIGINT` | 0.0% | Source attribute `LPOLY_` (BIGINT; publisher has not released a separate field definition). |
| `RPOLY_` | `BIGINT` | 0.0% | Source attribute `RPOLY_` (BIGINT; publisher has not released a separate field definition). |
| `LENGTH` | `DOUBLE` | 0.0% | Source attribute `LENGTH` (DOUBLE; publisher has not released a separate field definition). |
| `UR31STREET` | `BIGINT` | 0.0% | Source attribute `UR31STREET` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_LAYER` | `VARCHAR` | 78.95% | Source attribute `IGDS_LAYER` (VARCHAR; publisher has not released a separate field definition). |
| `IGDS_TYPE` | `BIGINT` | 0.0% | Source attribute `IGDS_TYPE` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_LEVEL` | `BIGINT` | 0.0% | Source attribute `IGDS_LEVEL` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_GGNO` | `BIGINT` | 0.0% | Source attribute `IGDS_GGNO` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_CLASS` | `BIGINT` | 0.0% | Source attribute `IGDS_CLASS` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_PROPS` | `VARCHAR` | 78.95% | Source attribute `IGDS_PROPS` (VARCHAR; publisher has not released a separate field definition). |
| `IGDS_COLOR` | `BIGINT` | 0.0% | Source attribute `IGDS_COLOR` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_STYLE` | `BIGINT` | 0.0% | Source attribute `IGDS_STYLE` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_WEIGH` | `BIGINT` | 0.0% | Source attribute `IGDS_WEIGH` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_FONT` | `BIGINT` | 0.0% | Source attribute `IGDS_FONT` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_CPXID` | `BIGINT` | 0.0% | Source attribute `IGDS_CPXID` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_CPXTY` | `BIGINT` | 0.0% | Source attribute `IGDS_CPXTY` (BIGINT; publisher has not released a separate field definition). |
| `IGDS_OFFSE` | `BIGINT` | 0.0% | Source attribute `IGDS_OFFSE` (BIGINT; publisher has not released a separate field definition). |
| `FEATURE` | `VARCHAR` | 78.07% | Source attribute `FEATURE` (VARCHAR; publisher has not released a separate field definition). |
| `FEATURE_GE` | `VARCHAR` | 84.21% | Source attribute `FEATURE_GE` (VARCHAR; publisher has not released a separate field definition). |
| `TEXT` | `VARCHAR` | 77.19% | Source attribute `TEXT` (VARCHAR; publisher has not released a separate field definition). |
| `EXISTING` | `VARCHAR` | 0.0% | Source attribute `EXISTING` (VARCHAR; publisher has not released a separate field definition). |
| `LENGTH2` | `BIGINT` | 0.0% | Source attribute `LENGTH2` (BIGINT; publisher has not released a separate field definition). |
| `HAZARD` | `VARCHAR` | 84.21% | Source attribute `HAZARD` (VARCHAR; publisher has not released a separate field definition). |
| `Unique_ID` | `BIGINT` | 0.0% | Source attribute `Unique_ID` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Proposed_MTP/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Proposed_MTP/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 114
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
