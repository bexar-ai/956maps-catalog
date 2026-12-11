# Cameron County Unincorporated Subdivision Development Status

**[Open in data browser](https://956maps.com/#/parcels-and-property/cameron-subdivision-status/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

15 active unincorporated county subdivision development applications with plan status, apply/complete dates, and parcel numbers (layer 1).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-subdivision-status/cameron-subdivision-status.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Plan_Project` | `VARCHAR` | 0.0% | Source attribute `Plan_Project` (VARCHAR; publisher has not released a separate field definition). |
| `Parcel_Number` | `BIGINT` | 0.0% | Source attribute `Parcel_Number` (BIGINT; publisher has not released a separate field definition). |
| `Plan_Type` | `VARCHAR` | 0.0% | Source attribute `Plan_Type` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_Status` | `VARCHAR` | 0.0% | Source attribute `Plan_Status` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_Number` | `VARCHAR` | 0.0% | Source attribute `Plan_Number` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_District` | `VARCHAR` | 0.0% | Source attribute `Plan_District` (VARCHAR; publisher has not released a separate field definition). |
| `Address` | `VARCHAR` | 80.0% | Source attribute `Address` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_Apply_Date` | `VARCHAR` | 0.0% | Source attribute `Plan_Apply_Date` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_Expire_Date` | `VARCHAR` | 40.0% | Source attribute `Plan_Expire_Date` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_Complete_Date` | `VARCHAR` | 66.67% | Source attribute `Plan_Complete_Date` (VARCHAR; publisher has not released a separate field definition). |
| `Plan_Description` | `VARCHAR` | 0.0% | Source attribute `Plan_Description` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `last_edited_date` | `TIMESTAMP WITH TIME ZONE` | 93.33% | Source attribute `last_edited_date` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Internal editor columns (`created_user`, `last_edited_user`) and unpopulated `created_date` were dropped.

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/SUBDIVISION_PUBLIC_STATUS_VIEW/FeatureServer/1](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/SUBDIVISION_PUBLIC_STATUS_VIEW/FeatureServer/1)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `15`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
