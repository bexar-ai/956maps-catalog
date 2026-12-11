# Cameron County Irrigation District No. 2 (CCID2) Canal Infrastructure

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/cameron-ccid2-canals/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

615 irrigation canal and pipeline segments in the San Benito/Rio Hondo area.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccid2-canals/cameron-ccid2-canals.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID_1` | `BIGINT` | 0.0% | Source attribute `OBJECTID_1` (BIGINT; publisher has not released a separate field definition). |
| `DIAM_IN` | `BIGINT` | 0.0% | Source attribute `DIAM_IN` (BIGINT; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 60.65% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 9.92% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE` | `VARCHAR` | 0.16% | Source attribute `TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `LINING` | `VARCHAR` | 15.12% | Source attribute `LINING` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE_LININ` | `VARCHAR` | 53.01% | Source attribute `TYPE_LININ` (VARCHAR; publisher has not released a separate field definition). |
| `LENGTH_FT` | `DOUBLE` | 0.0% | Source attribute `LENGTH_FT` (DOUBLE; publisher has not released a separate field definition). |
| `COMMENT` | `VARCHAR` | 78.54% | Source attribute `COMMENT` (VARCHAR; publisher has not released a separate field definition). |
| `LENGTH_MI` | `DOUBLE` | 0.0% | Source attribute `LENGTH_MI` (DOUBLE; publisher has not released a separate field definition). |
| `INSTALLED` | `VARCHAR` | 76.42% | Source attribute `INSTALLED` (VARCHAR; publisher has not released a separate field definition). |
| `Prop_Line` | `VARCHAR` | 99.67% | Source attribute `Prop_Line` (VARCHAR; publisher has not released a separate field definition). |
| `Dist_Priva` | `VARCHAR` | 98.86% | Source attribute `Dist_Priva` (VARCHAR; publisher has not released a separate field definition). |
| `X` | `DOUBLE` | 29.92% | Source attribute `X` (BIGINT; publisher has not released a separate field definition). |
| `Y` | `DOUBLE` | 29.92% | Source attribute `Y` (BIGINT; publisher has not released a separate field definition). |
| `R_O_W_` | `BIGINT` | 0.0% | Source attribute `R_O_W_` (BIGINT; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape_Le_1` | `DOUBLE` | 0.0% | Source attribute `Shape_Le_1` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID_2` | `VARCHAR` | 0.0% | Source attribute `GlobalID_2` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Zero-coordinate State Plane placeholders (`X = 0`, `Y = 0` on 184 of 615 rows) were nulled; feature geometry in `OGC:CRS84` is authoritative.
- Upstream `DISTRICT` uses multiple spelling variants for the same district (`CCID #2`, `CCID#2`, `CCID # 2`, `CCID2`) and `LINING`/`TYPE_LININ` mix uppercase and lowercase values.

## License & Provenance

- **Producer:** Cameron County Irrigation District No. 2
- **Upstream source:** [https://services1.arcgis.com/Po4Ovr1TE8RGH4jw/arcgis/rest/services/CCID2_Infrastructure_May_2023/FeatureServer/0](https://services1.arcgis.com/Po4Ovr1TE8RGH4jw/arcgis/rest/services/CCID2_Infrastructure_May_2023/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `615`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
