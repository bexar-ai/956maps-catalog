# City of Brownsville Subdivisions

**[Open in data browser](https://956maps.com/#/parcels-and-property/cob-subdivisions/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

2,257 platted subdivisions with approval/recording dates, utility service status, and plat links.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-subdivisions/cob-subdivisions.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `SUBNAME` | `VARCHAR` | 0.09% | Source attribute `SUBNAME` (VARCHAR; publisher has not released a separate field definition). |
| `DATE_APPVD` | `VARCHAR` | 9.22% | Source attribute `DATE_APPVD` (VARCHAR; publisher has not released a separate field definition). |
| `DATE_AACPT` | `VARCHAR` | 44.41% | Source attribute `DATE_AACPT` (VARCHAR; publisher has not released a separate field definition). |
| `E_SERVED` | `VARCHAR` | 44.9% | Source attribute `E_SERVED` (VARCHAR; publisher has not released a separate field definition). |
| `W_SERVED` | `VARCHAR` | 45.79% | Source attribute `W_SERVED` (VARCHAR; publisher has not released a separate field definition). |
| `WW_SERVED` | `VARCHAR` | 45.79% | Source attribute `WW_SERVED` (VARCHAR; publisher has not released a separate field definition). |
| `FP_STATUS` | `VARCHAR` | 90.91% | Source attribute `FP_STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `ADJUSTED` | `VARCHAR` | 27.7% | Source attribute `ADJUSTED` (VARCHAR; publisher has not released a separate field definition). |
| `E_CERTIF` | `VARCHAR` | 13.96% | Source attribute `E_CERTIF` (VARCHAR; publisher has not released a separate field definition). |
| `W_CERTIF` | `VARCHAR` | 22.12% | Source attribute `W_CERTIF` (VARCHAR; publisher has not released a separate field definition). |
| `WW_CERTIF` | `VARCHAR` | 22.38% | Source attribute `WW_CERTIF` (VARCHAR; publisher has not released a separate field definition). |
| `T_ADDRESS` | `DOUBLE` | 7.05% | Source attribute `T_ADDRESS` (DOUBLE; publisher has not released a separate field definition). |
| `T_E_SERVE` | `DOUBLE` | 7.05% | Source attribute `T_E_SERVE` (DOUBLE; publisher has not released a separate field definition). |
| `T_W_SERVE` | `DOUBLE` | 7.05% | Source attribute `T_W_SERVE` (DOUBLE; publisher has not released a separate field definition). |
| `T_S_SERVE` | `DOUBLE` | 7.05% | Source attribute `T_S_SERVE` (DOUBLE; publisher has not released a separate field definition). |
| `PLAT_LINK` | `VARCHAR` | 14.05% | Source attribute `PLAT_LINK` (VARCHAR; publisher has not released a separate field definition). |
| `T_IMAGES` | `DOUBLE` | 7.05% | Source attribute `T_IMAGES` (DOUBLE; publisher has not released a separate field definition). |
| `IMP_FEES` | `VARCHAR` | 10.73% | Source attribute `IMP_FEES` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Sub_Code` | `VARCHAR` | 15.12% | Source attribute `Sub_Code` (VARCHAR; publisher has not released a separate field definition). |
| `DATE_RECRD` | `VARCHAR` | 4.7% | Source attribute `DATE_RECRD` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/SUBDIVISIONS_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/SUBDIVISIONS_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 2,256
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
