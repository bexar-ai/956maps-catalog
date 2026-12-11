# Cameron County Early Voting Polling Places

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-early-voting-locations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

25 countywide early voting polling location points (updated Oct 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-early-voting-locations/cameron-early-voting-locations.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `objectId` | `BIGINT` | 0.0% | Source attribute `objectId` (BIGINT; publisher has not released a separate field definition). |
| `excel_row_id` | `BIGINT` | 0.0% | rowId (source field `excel_row_id`). |
| `FIELD_NAME_A` | `VARCHAR` | 0.0% | LOCATION (source field `FIELD_NAME_A`). |
| `FIELD_NAME_B` | `VARCHAR` | 0.0% | ADDRESS (source field `FIELD_NAME_B`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County Elections / City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Cameron_County_Early_Voting_Polling_Places_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Cameron_County_Early_Voting_Polling_Places_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `25`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
