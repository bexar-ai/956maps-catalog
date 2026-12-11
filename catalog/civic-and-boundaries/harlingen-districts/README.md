# City of Harlingen Single-Member City Commission Districts

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/harlingen-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

5 City Commission single-member districts.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/harlingen-districts/harlingen-districts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 0.0% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `ID` | `BIGINT` | 0.0% | Source attribute `ID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | City Commissioner (source field `NAME`). |
| `WEBSITE` | `VARCHAR` | 0.0% | Website (source field `WEBSITE`). |
| `ADDRESS` | `VARCHAR` | 0.0% | Address (source field `ADDRESS`). |
| `FACEBOOK` | `VARCHAR` | 0.0% | Facebook (source field `FACEBOOK`). |
| `TWITTER` | `VARCHAR` | 0.0% | Twitter (source field `TWITTER`). |
| `YOUTUBE` | `VARCHAR` | 0.0% | YouTube Channel (source field `YOUTUBE`). |
| `TERM` | `VARCHAR` | 0.0% | Term Dates (source field `TERM`). |
| `ELECTED` | `VARCHAR` | 0.0% | Elected Date (source field `ELECTED`). |
| `PHOTO` | `VARCHAR` | 0.0% | Photo (source field `PHOTO`). |
| `MEETINGS` | `VARCHAR` | 0.0% | Meetings & Agendas (source field `MEETINGS`). |
| `OTHER` | `VARCHAR` | 0.0% | Other (source field `OTHER`). |
| `Mayor_Photo` | `VARCHAR` | 0.0% | Source attribute `Mayor_Photo` (VARCHAR; publisher has not released a separate field definition). |
| `Mayor_Name` | `VARCHAR` | 0.0% | Source attribute `Mayor_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Single_Member_Districts_2022/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Single_Member_Districts_2022/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 5
- **PMTiles zoom range:** z8–z12

- **Privacy redactions:** Stripped upstream PII/account fields: `EMAIL`, `MOBILE`, `PHONE`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
