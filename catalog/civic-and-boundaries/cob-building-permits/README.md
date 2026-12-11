# City of Brownsville Issued Building Permits

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cob-building-permits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Live Accela issued building permits (~19.8k records) with permit category, type, status, job value, submit/issue dates, and work description.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-building-permits/cob-building-permits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `PermitNumber` | `VARCHAR` | 0.0% | Permit Number (source field `PermitNumber`). |
| `PermitCategory` | `VARCHAR` | 0.0% | Permit Category (source field `PermitCategory`). |
| `PermitType` | `VARCHAR` | 0.0% | Permit Type (source field `PermitType`). |
| `Address` | `VARCHAR` | 0.0% | Source attribute `Address` (VARCHAR; publisher has not released a separate field definition). |
| `PermitStatus` | `VARCHAR` | 0.0% | Permit Status (source field `PermitStatus`). |
| `WorkDescription` | `VARCHAR` | 0.22% | Work Description (source field `WorkDescription`). |
| `ACAURL` | `VARCHAR` | 0.0% | ACA URL (source field `ACAURL`). |
| `JobValue` | `DOUBLE` | 0.0% | Job Value (source field `JobValue`). |
| `RecordType` | `VARCHAR` | 0.0% | Record Type (source field `RecordType`). |
| `SubmitDate` | `VARCHAR` | 0.0% | Date Submitted (source field `SubmitDate`). |
| `IssuedDate` | `VARCHAR` | 0.0% | Issued Date (source field `IssuedDate`). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Creator` | `VARCHAR` | 0.0% | Source attribute `Creator` (VARCHAR; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Editor` | `VARCHAR` | 0.0% | Source attribute `Editor` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Privacy hygiene: regex-redacted personal email addresses and US phone numbers (27 cells) from free-text `WorkDescription` notes.
- Dropped upstream 100%-null columns (`Occupancy`, `OccupancySubtype`) and ArcGIS `GlobalID`, and converted whitespace-only strings to SQL `NULL`.

## License & Provenance

- **Producer:** City of Brownsville Planning & Redevelopment / Accela
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Issued_Building_Permits_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Issued_Building_Permits_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 19,335
- **PMTiles zoom range:** z8–z13

- **Privacy redactions:** Stripped upstream PII/account fields: `ApplicationName`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
