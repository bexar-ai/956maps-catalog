# Brownsville PUB Lead & Copper Service Line Inventory (LCRR)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/bpub-lead-service-lines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

59,855 EPA Lead & Copper Rule Revisions water service line records with utility-side & customer-side pipe material and replacement status.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/bpub-lead-service-lines/bpub-lead-service-lines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Address (source field `address`). |
| `utilmaterial` | `VARCHAR` | 0.31% | Utility Material (source field `utilmaterial`). |
| `utilstatus` | `DOUBLE` | 1.98% | Utility Status (source field `utilstatus`). |
| `custmaterial` | `VARCHAR` | 0.31% | Customer Material (source field `custmaterial`). |
| `custdiameter` | `DOUBLE` | 1.99% | Customer Diameter (source field `custdiameter`). |
| `custstatus` | `DOUBLE` | 1.98% | Customer Status (source field `custstatus`). |
| `bothsidesstatus` | `VARCHAR` | 0.31% | Entire Service Line Status (source field `bothsidesstatus`). |
| `yearstructbuilt` | `BIGINT` | 0.0% | Year Structure Built (source field `yearstructbuilt`). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- 964 exact duplicate records (matching attributes and geometry, differing only by `OBJECTID`/`GlobalID`), 32 completely unpopulated upstream columns, and internal editor username columns (`Creator`/`Editor`) were removed.
- Street-address service line material records are published as a public inventory under the U.S. EPA Lead and Copper Rule Revisions (LCRR). Multiple service connections can share a street address or parcel point (1,781 repeated addresses upstream).

## License & Provenance

- **Producer:** Brownsville Public Utilities Board / EPA LCRR
- **Upstream source:** [https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/LCRR_gdb/FeatureServer/0](https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/LCRR_gdb/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 59,855
- **PMTiles zoom range:** z8–z13

- **Privacy redactions:** Stripped upstream PII/account fields: `accountid`, `custassetid`, `utilassetid`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
