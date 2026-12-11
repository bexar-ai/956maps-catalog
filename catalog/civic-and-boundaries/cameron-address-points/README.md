# Cameron County Authoritative 9-1-1 Address Points (June 2026)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-address-points/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

177,396 countywide 9-1-1 structure address points (CC_HSE_ADDRESS_POINTS_6_26) with street components, ZIP, community, subdivision, and structure type across all 19 cities and unincorporated areas.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-address-points/cameron-address-points.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `address` | `VARCHAR` | 0.0% | Address (source field `address`). |
| `addchanged` | `VARCHAR` | 65.48% | Source attribute `addchanged` (VARCHAR; publisher has not released a separate field definition). |
| `LOT_` | `VARCHAR` | 16.88% | Source attribute `LOT_` (VARCHAR; publisher has not released a separate field definition). |
| `Block_` | `VARCHAR` | 13.17% | Source attribute `Block_` (VARCHAR; publisher has not released a separate field definition). |
| `Subdivisio` | `VARCHAR` | 2.8% | Source attribute `Subdivisio` (VARCHAR; publisher has not released a separate field definition). |
| `Struc_type` | `VARCHAR` | 0.04% | Source attribute `Struc_type` (VARCHAR; publisher has not released a separate field definition). |
| `HouseDescr` | `VARCHAR` | 31.83% | Source attribute `HouseDescr` (VARCHAR; publisher has not released a separate field definition). |
| `City_Post_` | `VARCHAR` | 0.0% | USPS postal city name (13 distinct values; omits municipalities without separate post offices such as Starbase, Palm Valley, Combes, Primera, Laguna Vista, Bayview, Indian Lake, Los Indios, and Rangerville). |
| `zipcode` | `VARCHAR` | 0.0% | 5-digit USPS ZIP code normalized from float (`78520.0` -> `'78520'`). |
| `TAXID` | `VARCHAR` | 4.79% | Source attribute `TAXID` (VARCHAR; publisher has not released a separate field definition). |
| `Alt_Address` | `VARCHAR` | 98.77% | Source attribute `Alt_Address` (VARCHAR; publisher has not released a separate field definition). |
| `community` | `VARCHAR` | 0.0% | Jurisdictional/municipal community name (20 distinct values covering all 19 incorporated cities including Starbase and Palm Valley, plus `CAMERON COUNTY` for unincorporated areas). |
| `ST_NUM` | `DOUBLE` | 0.0% | Source attribute `ST_NUM` (DOUBLE; publisher has not released a separate field definition). |
| `NEWSTNAME` | `VARCHAR` | 0.0% | Source attribute `NEWSTNAME` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTTYPE` | `VARCHAR` | 16.74% | Source attribute `NEWSTTYPE` (VARCHAR; publisher has not released a separate field definition). |
| `PREDIR` | `VARCHAR` | 78.65% | Source attribute `PREDIR` (VARCHAR; publisher has not released a separate field definition). |
| `SUF_DIR` | `VARCHAR` | 98.52% | Source attribute `SUF_DIR` (VARCHAR; publisher has not released a separate field definition). |
| `unit` | `VARCHAR` | 87.12% | UNIT (source field `unit`). |
| `Comment` | `VARCHAR` | 0.04% | Source attribute `Comment` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Normalized `zipcode` from `DOUBLE` to 5-char `VARCHAR`, converted whitespace-only strings to SQL `NULL`, and dropped redundant/system columns (`GOOGLE_LIN`, `globalid`, `LATITUDE_Y`, `LONGITUDE_`, and 100%-empty `created_user`/`last_edited_user`).
- Use `community` (20 values, covering all 19 municipalities including Starbase and Palm Valley plus `CAMERON COUNTY`) for jurisdictional analysis; `City_Post_` carries only 13 USPS postal cities.

## License & Provenance

- **Producer:** Cameron County CCDOT / CCECD 9-1-1 GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/ADDRESS_POINTS/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/ADDRESS_POINTS/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `177,396`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
