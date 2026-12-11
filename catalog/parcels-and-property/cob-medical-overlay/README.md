# City of Brownsville Medical Overlay District

**[Open in data browser](https://956maps.com/#/parcels-and-property/cob-medical-overlay/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Brownsville Medical Overlay zoning district boundary.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-medical-overlay/cob-medical-overlay.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `objectid` | `BIGINT` | 0.0% | OBJECTID (source field `objectid`). |
| `id` | `DOUBLE` | 50.0% | Id (source field `id`). |
| `name` | `VARCHAR` | 0.0% | Name (source field `name`). |
| `description` | `VARCHAR` | 50.0% | Description (source field `description`). |
| `comment` | `VARCHAR` | 50.0% | Comment (source field `comment`). |
| `globalid` | `VARCHAR` | 0.0% | Source attribute `globalid` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `DateApproved` | `DOUBLE` | 100.0% | Date Approved (source field `DateApproved`). |
| `Department` | `VARCHAR` | 50.0% | Source attribute `Department` (VARCHAR; publisher has not released a separate field definition). |
| `Ord_Numb` | `DOUBLE` | 100.0% | Ordinance Number (source field `Ord_Numb`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Medical_Overlay_District_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Medical_Overlay_District_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 2
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
