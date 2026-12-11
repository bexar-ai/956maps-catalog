# City of La Feria 9-1-1 Streets

**[Open in data browser](https://956maps.com/#/transportation-and-borders/la-feria-streets/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

409 street centerlines with 9-1-1 address ranges and road classifications (FULL_NAME is street name, not PII).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/la-feria-streets/la-feria-streets.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID_1` | `DOUBLE` | 26.89% | OBJECTID (source field `OBJECTID_1`). |
| `AUTHORITY_911` | `VARCHAR` | 0.0% | 9-1-1 AUTHORITY (source field `AUTHORITY_911`). |
| `LEFTFROM` | `DOUBLE` | 26.89% | LEFT FROM RANGE (source field `LEFTFROM`). |
| `LEFTTO` | `DOUBLE` | 26.89% | LEFT TO RANGE (source field `LEFTTO`). |
| `RIGHTFROM` | `DOUBLE` | 26.89% | RIGHT FROM RANGE (source field `RIGHTFROM`). |
| `RIGHTTO` | `DOUBLE` | 26.89% | RIGHT TO RANGE (source field `RIGHTTO`). |
| `PARITYRIGHT` | `DOUBLE` | 100.0% | PARITY RIGHT (source field `PARITYRIGHT`). |
| `PARTITYLEFT` | `DOUBLE` | 100.0% | PARITY LEFT (source field `PARTITYLEFT`). |
| `FULL_NAME` | `VARCHAR` | 9.29% | FULL NAME (source field `FULL_NAME`). |
| `STPREDIR` | `VARCHAR` | 87.53% | STREET PRE-DIRECTIONAL (source field `STPREDIR`). |
| `STNAME` | `VARCHAR` | 9.29% | STREET NAME (source field `STNAME`). |
| `STTYPE` | `VARCHAR` | 44.5% | STREET TYPE (source field `STTYPE`). |
| `STPOSTDIR` | `VARCHAR` | 97.56% | STREET POST-DIRECTIONAL (source field `STPOSTDIR`). |
| `ROADCLASS` | `VARCHAR` | 0.0% | Source attribute `ROADCLASS` (VARCHAR; publisher has not released a separate field definition). |
| `CITY_LEFT` | `DOUBLE` | 100.0% | CITY LEFT (source field `CITY_LEFT`). |
| `CITY_RIGHT` | `DOUBLE` | 100.0% | CITY RIGHT (source field `CITY_RIGHT`). |
| `SUBDIVISION_LEFT` | `DOUBLE` | 100.0% | SUBDIVISION LEFT (source field `SUBDIVISION_LEFT`). |
| `SUBDIVISION_RIGHT` | `DOUBLE` | 100.0% | SUBDIVISION RIGHT (source field `SUBDIVISION_RIGHT`). |
| `ZIPCODE_LEFT` | `VARCHAR` | 59.9% | ZIPCODE LEFT (source field `ZIPCODE_LEFT`). |
| `ZIPCODE_RIGHT` | `VARCHAR` | 59.17% | ZIPCODE RIGHT (source field `ZIPCODE_RIGHT`). |
| `POSTAL_COMMUNITY_LEFT` | `DOUBLE` | 100.0% | POSTAL COMMUNITY LEFT (source field `POSTAL_COMMUNITY_LEFT`). |
| `POSTAL_COMMUNITY_RIGHT` | `DOUBLE` | 100.0% | POSTAL COMMUNITY RIGHT (source field `POSTAL_COMMUNITY_RIGHT`). |
| `JURISDICTION_LEFT` | `DOUBLE` | 100.0% | JURISDICTION LEFT (source field `JURISDICTION_LEFT`). |
| `JURISDICTION_RIGHT` | `DOUBLE` | 100.0% | JURISDICTION RIGHT (source field `JURISDICTION_RIGHT`). |
| `REGION` | `DOUBLE` | 100.0% | Source attribute `REGION` (INTEGER; publisher has not released a separate field definition). |
| `CREATED` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CREATED` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `CREATOR` | `VARCHAR` | 0.0% | Source attribute `CREATOR` (VARCHAR; publisher has not released a separate field definition). |
| `UPDATED` | `DOUBLE` | 100.0% | Source attribute `UPDATED` (INTEGER; publisher has not released a separate field definition). |
| `EDITOR` | `DOUBLE` | 100.0% | Source attribute `EDITOR` (INTEGER; publisher has not released a separate field definition). |
| `UPDATE_NOTES` | `DOUBLE` | 100.0% | UPDATE NOTES (source field `UPDATE_NOTES`). |
| `SOURCE` | `VARCHAR` | 0.0% | Source attribute `SOURCE` (VARCHAR; publisher has not released a separate field definition). |
| `COMMENT_NOTES` | `DOUBLE` | 100.0% | COMMENTS/NOTES (source field `COMMENT_NOTES`). |
| `STATUS` | `INTEGER` | 100.0% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `PROCESS` | `INTEGER` | 100.0% | Source attribute `PROCESS` (VARCHAR; publisher has not released a separate field definition). |
| `QUESTIONS` | `DOUBLE` | 100.0% | Source attribute `QUESTIONS` (INTEGER; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of La Feria GIS
- **Upstream source:** [https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_STREETS_VIEW/FeatureServer/0](https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_STREETS_VIEW/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `409`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
