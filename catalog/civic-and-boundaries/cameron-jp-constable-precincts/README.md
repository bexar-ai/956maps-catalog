# Cameron County Justice of the Peace & Constable Precincts

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-jp-constable-precincts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

5 JP & Constable precinct polygons with 2020 population, VAP, and court office phone/names.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-jp-constable-precincts/cameron-jp-constable-precincts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `BIGINT` | 0.0% | Source attribute `ID` (BIGINT; publisher has not released a separate field definition). |
| `CC_Elec_ID` | `VARCHAR` | 0.0% | Source attribute `CC_Elec_ID` (VARCHAR; publisher has not released a separate field definition). |
| `JP_PCT` | `VARCHAR` | 0.0% | Source attribute `JP_PCT` (VARCHAR; publisher has not released a separate field definition). |
| `JP_TITLE` | `VARCHAR` | 0.0% | Source attribute `JP_TITLE` (VARCHAR; publisher has not released a separate field definition). |
| `JP_NAME` | `VARCHAR` | 0.0% | Source attribute `JP_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `CONS_PCT` | `VARCHAR` | 0.0% | Source attribute `CONS_PCT` (VARCHAR; publisher has not released a separate field definition). |
| `CONS_TITLE` | `VARCHAR` | 0.0% | Source attribute `CONS_TITLE` (VARCHAR; publisher has not released a separate field definition). |
| `CONS_NAME` | `VARCHAR` | 0.0% | Source attribute `CONS_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `CONS_PH` | `VARCHAR` | 0.0% | Source attribute `CONS_PH` (VARCHAR; publisher has not released a separate field definition). |
| `TOTAL_POP_` | `BIGINT` | 0.0% | Source attribute `TOTAL_POP_` (BIGINT; publisher has not released a separate field definition). |
| `Elec_Pop_2` | `BIGINT` | 0.0% | Source attribute `Elec_Pop_2` (BIGINT; publisher has not released a separate field definition). |
| `TOTAL_VAP_` | `BIGINT` | 0.0% | Source attribute `TOTAL_VAP_` (BIGINT; publisher has not released a separate field definition). |
| `Elec_VAP_P` | `BIGINT` | 0.0% | Source attribute `Elec_VAP_P` (BIGINT; publisher has not released a separate field definition). |
| `VoterCode` | `VARCHAR` | 0.0% | Source attribute `VoterCode` (VARCHAR; publisher has not released a separate field definition). |
| `Acres` | `BIGINT` | 0.0% | Source attribute `Acres` (BIGINT; publisher has not released a separate field definition). |
| `SqMi` | `BIGINT` | 0.0% | Source attribute `SqMi` (BIGINT; publisher has not released a separate field definition). |
| `JpConsDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `JpConsDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Modified` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `Modified` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT / Elections GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/JP_Constables/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/JP_Constables/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `5`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
