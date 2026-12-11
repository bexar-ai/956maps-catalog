# City of Brownsville Planned Development (PD) Districts

**[Open in data browser](https://956maps.com/#/parcels-and-property/cob-zoning-pd/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Planned Development zoning districts with ordinance references and planning notes.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-zoning-pd/cob-zoning-pd.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `DOUBLE` | 100.0% | Source attribute `ID` (INTEGER; publisher has not released a separate field definition). |
| `AREA` | `DOUBLE` | 93.55% | Source attribute `AREA` (DOUBLE; publisher has not released a separate field definition). |
| `PLANNING_D` | `DOUBLE` | 93.55% | Source attribute `PLANNING_D` (DOUBLE; publisher has not released a separate field definition). |
| `ORDINANCE_` | `VARCHAR` | 54.84% | Source attribute `ORDINANCE_` (VARCHAR; publisher has not released a separate field definition). |
| `COMMENTS` | `VARCHAR` | 54.84% | Source attribute `COMMENTS` (VARCHAR; publisher has not released a separate field definition). |
| `NOTES` | `VARCHAR` | 61.29% | Source attribute `NOTES` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 64.52% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `LABEL` | `VARCHAR` | 64.52% | Source attribute `LABEL` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Zoning_PD_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Zoning_PD_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 31
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
