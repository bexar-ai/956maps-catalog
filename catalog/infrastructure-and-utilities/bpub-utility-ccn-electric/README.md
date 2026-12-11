# Brownsville PUB Electric Utility CCN Boundaries

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/bpub-utility-ccn-electric/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

88 electric service CCN polygons (layer 2; layers 0 and 1 provide Wastewater and Water CCN boundaries).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/bpub-utility-ccn-electric/bpub-utility-ccn-electric.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID_12` | `BIGINT` | 0.0% | Source attribute `OBJECTID_12` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID_1` | `DOUBLE` | 6.82% | Source attribute `OBJECTID_1` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID_2` | `DOUBLE` | 6.82% | Source attribute `OBJECTID_2` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID_3` | `DOUBLE` | 6.82% | Source attribute `OBJECTID_3` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID_4` | `DOUBLE` | 6.82% | Source attribute `OBJECTID_4` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID_5` | `DOUBLE` | 6.82% | Source attribute `OBJECTID_5` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID` | `DOUBLE` | 6.82% | Source attribute `OBJECTID` (DOUBLE; publisher has not released a separate field definition). |
| `AREA` | `DOUBLE` | 0.0% | GISDBA.Electric_Cert_Areas.AREA (source field `AREA`). |
| `PERIMETER` | `DOUBLE` | 0.0% | Source attribute `PERIMETER` (DOUBLE; publisher has not released a separate field definition). |
| `ELECBND_` | `DOUBLE` | 6.82% | Source attribute `ELECBND_` (DOUBLE; publisher has not released a separate field definition). |
| `ELEC_CERTI` | `VARCHAR` | 0.0% | Source attribute `ELEC_CERTI` (VARCHAR; publisher has not released a separate field definition). |
| `ACRES` | `BIGINT` | 0.0% | Source attribute `ACRES` (BIGINT; publisher has not released a separate field definition). |
| `SQMI` | `DOUBLE` | 0.0% | Source attribute `SQMI` (DOUBLE; publisher has not released a separate field definition). |
| `WORKREQUES` | `INTEGER` | 100.0% | Source attribute `WORKREQUES` (VARCHAR; publisher has not released a separate field definition). |
| `DESIGNID` | `VARCHAR` | 68.18% | Source attribute `DESIGNID` (VARCHAR; publisher has not released a separate field definition). |
| `WORKLOCATI` | `VARCHAR` | 98.86% | Source attribute `WORKLOCATI` (VARCHAR; publisher has not released a separate field definition). |
| `WORKFLOWST` | `DOUBLE` | 6.82% | Source attribute `WORKFLOWST` (DOUBLE; publisher has not released a separate field definition). |
| `WORKFUNCTI` | `DOUBLE` | 6.82% | Source attribute `WORKFUNCTI` (DOUBLE; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `GLOBALID` | `VARCHAR` | 0.0% | Source attribute `GLOBALID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Brownsville Public Utilities Board / PUC Texas
- **Upstream source:** [https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Utility_CCN_Boundaries/FeatureServer/2](https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Utility_CCN_Boundaries/FeatureServer/2)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 88
- **PMTiles zoom range:** z8–z13
- **Mirror sync timestamp:** See `updated` in `collection.json`.
