# Cameron County Authoritative 9-1-1 Street Centerlines

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cameron-streets-911/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

27,114 countywide 9-1-1 road centerlines (CamCoGIS.DBO.newrds) with address ranges, surface type, road width, speed limit, and left/right city/ZIP.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-streets-911/cameron-streets-911.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Street` | `VARCHAR` | 0.0% | Source attribute `Street` (VARCHAR; publisher has not released a separate field definition). |
| `FromLeft` | `BIGINT` | 0.69% | Source attribute `FromLeft` (DOUBLE; publisher has not released a separate field definition). |
| `ToLeft` | `BIGINT` | 2.45% | Source attribute `ToLeft` (DOUBLE; publisher has not released a separate field definition). |
| `FromRight` | `BIGINT` | 0.69% | Source attribute `FromRight` (DOUBLE; publisher has not released a separate field definition). |
| `ToRight` | `BIGINT` | 0.72% | Source attribute `ToRight` (DOUBLE; publisher has not released a separate field definition). |
| `SURFACE` | `VARCHAR` | 31.51% | Source attribute `SURFACE` (VARCHAR; publisher has not released a separate field definition). |
| `WIDTH` | `VARCHAR` | 91.76% | Source attribute `WIDTH` (VARCHAR; publisher has not released a separate field definition). |
| `LCITY` | `VARCHAR` | 0.35% | Source attribute `LCITY` (VARCHAR; publisher has not released a separate field definition). |
| `RCITY` | `VARCHAR` | 0.34% | Source attribute `RCITY` (VARCHAR; publisher has not released a separate field definition). |
| `STREET_LEG` | `VARCHAR` | 82.82% | Source attribute `STREET_LEG` (VARCHAR; publisher has not released a separate field definition). |
| `COMMUNITY` | `VARCHAR` | 0.34% | Source attribute `COMMUNITY` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTDIRP` | `VARCHAR` | 70.88% | Source attribute `NEWSTDIRP` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTNAME` | `VARCHAR` | 0.1% | Source attribute `NEWSTNAME` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTTYPE` | `VARCHAR` | 21.58% | Source attribute `NEWSTTYPE` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTDIR` | `VARCHAR` | 96.85% | Source attribute `NEWSTDIR` (VARCHAR; publisher has not released a separate field definition). |
| `SEG_LEN_MI` | `DOUBLE` | 0.53% | Source attribute `SEG_LEN_MI` (DOUBLE; publisher has not released a separate field definition). |
| `SEG_LEN_FT` | `DOUBLE` | 0.53% | Source attribute `SEG_LEN_FT` (DOUBLE; publisher has not released a separate field definition). |
| `ZIPCODE_L` | `VARCHAR` | 0.41% | Source attribute `ZIPCODE_L` (VARCHAR; publisher has not released a separate field definition). |
| `ZIPCODE_R` | `VARCHAR` | 0.36% | Source attribute `ZIPCODE_R` (VARCHAR; publisher has not released a separate field definition). |
| `POSTAL` | `VARCHAR` | 0.35% | Source attribute `POSTAL` (VARCHAR; publisher has not released a separate field definition). |
| `Cty_or_Rur` | `VARCHAR` | 0.36% | Source attribute `Cty_or_Rur` (VARCHAR; publisher has not released a separate field definition). |
| `Street_Lab` | `VARCHAR` | 0.41% | Source attribute `Street_Lab` (VARCHAR; publisher has not released a separate field definition). |
| `SPEED_LIMI` | `VARCHAR` | 0.94% | Source attribute `SPEED_LIMI` (VARCHAR; publisher has not released a separate field definition). |
| `OneWay` | `VARCHAR` | 0.8% | Source attribute `OneWay` (VARCHAR; publisher has not released a separate field definition). |
| `Side_B_O_E` | `VARCHAR` | 0.8% | Source attribute `Side_B_O_E` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Address range columns (`FromLeft`, `ToLeft`, `FromRight`, `ToRight`) were cast from `DOUBLE` to integer with `9999`/`99999` sentinel values nulled, whitespace strings converted to `NULL`, and exact duplicate rows deduplicated.
- Upstream highway segments (e.g., `INTERSTATE 69 E`, `N EXPRESSWAY 77/83`) use placeholder address range `88001–88099`, and 44 boundary-adjacent segments extend into Hidalgo/Willacy counties.

## License & Provenance

- **Producer:** Cameron County CCDOT / CCECD 9-1-1 GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/STREETS/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/STREETS/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `27,105`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
