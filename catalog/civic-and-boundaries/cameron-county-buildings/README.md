# Cameron County Government & Public Buildings

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-county-buildings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

228 county buildings, fire stations, libraries, courthouses, and parks buildings with square footage, year built, and address (PHONE is public office phone).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-county-buildings/cameron-county-buildings.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `CONFIRM` | `VARCHAR` | 1.75% | Source attribute `CONFIRM` (VARCHAR; publisher has not released a separate field definition). |
| `BUILDID` | `BIGINT` | 0.0% | Source attribute `BUILDID` (BIGINT; publisher has not released a separate field definition). |
| `Building_Description` | `VARCHAR` | 0.0% | Building Description (source field `Building_Description`). |
| `FULL_ADDRESS` | `VARCHAR` | 0.0% | FULL ADDRESS (source field `FULL_ADDRESS`). |
| `OLD_ADDRESS` | `VARCHAR` | 92.54% | OLD ADDRESS (source field `OLD_ADDRESS`). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.44% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `ZIPCODE` | `VARCHAR` | 0.88% | 5-digit USPS ZIP code normalized from float (`78520.0` -> `'78520'`). |
| `ALIAS` | `VARCHAR` | 97.81% | Source attribute `ALIAS` (VARCHAR; publisher has not released a separate field definition). |
| `Square_Footage` | `DOUBLE` | 23.68% | Square Footage (source field `Square_Footage`). |
| `Year_Built` | `DOUBLE` | 32.89% | Year Built (source field `Year_Built`). |
| `Floors` | `VARCHAR` | 44.3% | Source attribute `Floors` (VARCHAR; publisher has not released a separate field definition). |
| `Roof_Age` | `DOUBLE` | 57.89% | Roof Age (source field `Roof_Age`). |
| `Construction` | `VARCHAR` | 48.25% | Source attribute `Construction` (VARCHAR; publisher has not released a separate field definition). |
| `ADDED` | `VARCHAR` | 96.49% | Source attribute `ADDED` (VARCHAR; publisher has not released a separate field definition). |
| `PopupInfo` | `VARCHAR` | 0.0% | Source attribute `PopupInfo` (VARCHAR; publisher has not released a separate field definition). |
| `LOCATION` | `VARCHAR` | 0.0% | Source attribute `LOCATION` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE` | `VARCHAR` | 0.0% | Source attribute `TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Normalized `ZIPCODE` from `DOUBLE` to 5-char `VARCHAR` and converted 178 whitespace-only cells to SQL `NULL`.

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/County_Buildings/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/County_Buildings/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `228`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
