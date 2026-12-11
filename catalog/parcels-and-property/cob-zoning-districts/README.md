# City of Brownsville Zoning Districts

**[Open in data browser](https://956maps.com/#/parcels-and-property/cob-zoning-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official municipal zoning districts with ordinance numbers, Z_Cat codes, and acreage.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-zoning-districts/cob-zoning-districts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID_1` | `BIGINT` | 0.0% | Source attribute `OBJECTID_1` (BIGINT; publisher has not released a separate field definition). |
| `ORDINANCE_` | `VARCHAR` | 78.1% | Source attribute `ORDINANCE_` (VARCHAR; publisher has not released a separate field definition). |
| `COMMENTS` | `VARCHAR` | 0.17% | Source attribute `COMMENTS` (VARCHAR; publisher has not released a separate field definition). |
| `Z_Cat` | `VARCHAR` | 0.0% | Source attribute `Z_Cat` (VARCHAR; publisher has not released a separate field definition). |
| `ZoningFNI` | `VARCHAR` | 3.79% | Source attribute `ZoningFNI` (VARCHAR; publisher has not released a separate field definition). |
| `LASTUPDATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Last Update (source field `LASTUPDATE`). |
| `LASTEDITOR` | `VARCHAR` | 0.0% | Last Editor (source field `LASTEDITOR`). |
| `CREATEDATE` | `TIMESTAMP WITH TIME ZONE` | 98.1% | Date Created (source field `CREATEDATE`). |
| `CREATEDBY` | `DOUBLE` | 100.0% | Created By (source field `CREATEDBY`). |
| `Acres` | `DOUBLE` | 0.0% | Source attribute `Acres` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `WebLink` | `VARCHAR` | 0.34% | Web Link (source field `WebLink`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Zoning_District_Boundaries_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Zoning_District_Boundaries_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 580
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
