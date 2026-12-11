# City of Brownsville Building Footprints

**[Open in data browser](https://956maps.com/#/parcels-and-property/cob-building-footprints/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

98,209 municipal building footprint polygons with address count, electric meter count, and use type.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-building-footprints/cob-building-footprints.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `fid` | `BIGINT` | 0.0% | Source attribute `fid` (BIGINT; publisher has not released a separate field definition). |
| `objectid` | `DOUBLE` | 0.0% | OBJECTID (source field `objectid`). |
| `total_add` | `DOUBLE` | 0.0% | TOTAL_ADD (source field `total_add`). |
| `t_e_meters` | `DOUBLE` | 0.01% | T_E_METERS (source field `t_e_meters`). |
| `status` | `VARCHAR` | 99.99% | STATUS (source field `status`). |
| `type` | `VARCHAR` | 57.58% | TYPE (source field `type`). |
| `objectid_2` | `DOUBLE` | 0.0% | OBJECTID_2 (source field `objectid_2`). |
| `perimeter` | `DOUBLE` | 0.0% | PERIMETER (source field `perimeter`). |
| `source` | `DOUBLE` | 0.0% | SOURCE (source field `source`). |
| `name` | `VARCHAR` | 100.0% | NAME (source field `name`). |
| `shape_leng` | `DOUBLE` | 0.0% | SHAPE_LENG (source field `shape_leng`). |
| `shape_le_1` | `DOUBLE` | 0.0% | SHAPE_LE_1 (source field `shape_le_1`). |
| `globalid` | `VARCHAR` | 0.0% | Source attribute `globalid` (VARCHAR; publisher has not released a separate field definition). |
| `created_date` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `created_date` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `last_edited_date` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `last_edited_date` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Four upstream records had null/invalid geometries (`98,209` valid footprints retained from `98,213` upstream records). Blank whitespace strings were converted to `NULL`, unpopulated/constant-zero columns (`occupied`, `use_type`, `objectid_1`, `area`, `intersect_`) and internal editor columns (`created_user`, `last_edited_user`) were dropped, and implausible `t_e_meters` sentinel values (`>= 9995`, 9 rows) were nulled.
- Upstream `type` mixes text labels (`RESIDENTIAL`, `SENIR`) with numeric domain codes (`1`–`6`), and 19 footprints near `(-97.5797, 25.9424)` fall south of the TIGER Rio Grande boundary line.

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Building_Footprints_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Building_Footprints_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 98,209
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.
