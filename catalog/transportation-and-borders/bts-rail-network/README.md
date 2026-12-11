# BTS NTAD North American Rail Network (Union Pacific, CPKC & Port of Brownsville BRG)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/bts-rail-network/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Federal Railroad Administration (FRA) / USDOT BTS North American Rail Network lines across Cameron County, including Union Pacific mainlines, the CPKC international rail bridge to Matamoros, and OmniTRAX Brownsville & Rio Grande International Railway (BRG) industrial trackage inside the Port of Brownsville.

## Units & Domain Notes

`MILES` is segment track length in **miles**.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-rail-network/bts-rail-network.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `FRAARCID` | `BIGINT` | 0.0% | Source attribute `FRAARCID` (BIGINT; publisher has not released a separate field definition). |
| `FRFRANODE` | `BIGINT` | 0.0% | Source attribute `FRFRANODE` (BIGINT; publisher has not released a separate field definition). |
| `TOFRANODE` | `BIGINT` | 0.0% | Source attribute `TOFRANODE` (BIGINT; publisher has not released a separate field definition). |
| `STFIPS` | `VARCHAR` | 4.66% | Source attribute `STFIPS` (VARCHAR; publisher has not released a separate field definition). |
| `CNTYFIPS` | `VARCHAR` | 4.66% | Source attribute `CNTYFIPS` (VARCHAR; publisher has not released a separate field definition). |
| `STCNTYFIPS` | `VARCHAR` | 4.66% | Source attribute `STCNTYFIPS` (VARCHAR; publisher has not released a separate field definition). |
| `STATEAB` | `VARCHAR` | 0.0% | Source attribute `STATEAB` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTRY` | `VARCHAR` | 0.0% | Source attribute `COUNTRY` (VARCHAR; publisher has not released a separate field definition). |
| `FRADISTRCT` | `BIGINT` | 0.0% | Source attribute `FRADISTRCT` (BIGINT; publisher has not released a separate field definition). |
| `RROWNER1` | `VARCHAR` | 0.0% | Source attribute `RROWNER1` (VARCHAR; publisher has not released a separate field definition). |
| `RROWNER2` | `DOUBLE` | 100.0% | Source attribute `RROWNER2` (INTEGER; publisher has not released a separate field definition). |
| `RROWNER3` | `DOUBLE` | 100.0% | Source attribute `RROWNER3` (INTEGER; publisher has not released a separate field definition). |
| `TRKRGHTS1` | `VARCHAR` | 63.04% | Source attribute `TRKRGHTS1` (VARCHAR; publisher has not released a separate field definition). |
| `TRKRGHTS2` | `VARCHAR` | 92.55% | Source attribute `TRKRGHTS2` (VARCHAR; publisher has not released a separate field definition). |
| `TRKRGHTS3` | `VARCHAR` | 99.38% | Source attribute `TRKRGHTS3` (VARCHAR; publisher has not released a separate field definition). |
| `TRKRGHTS4` | `DOUBLE` | 100.0% | Source attribute `TRKRGHTS4` (INTEGER; publisher has not released a separate field definition). |
| `TRKRGHTS5` | `DOUBLE` | 100.0% | Source attribute `TRKRGHTS5` (INTEGER; publisher has not released a separate field definition). |
| `TRKRGHTS6` | `DOUBLE` | 100.0% | Source attribute `TRKRGHTS6` (INTEGER; publisher has not released a separate field definition). |
| `TRKRGHTS7` | `DOUBLE` | 100.0% | Source attribute `TRKRGHTS7` (INTEGER; publisher has not released a separate field definition). |
| `TRKRGHTS8` | `DOUBLE` | 100.0% | Source attribute `TRKRGHTS8` (INTEGER; publisher has not released a separate field definition). |
| `TRKRGHTS9` | `DOUBLE` | 100.0% | Source attribute `TRKRGHTS9` (INTEGER; publisher has not released a separate field definition). |
| `DIVISION` | `VARCHAR` | 68.94% | Source attribute `DIVISION` (VARCHAR; publisher has not released a separate field definition). |
| `SUBDIV` | `VARCHAR` | 33.23% | Source attribute `SUBDIV` (VARCHAR; publisher has not released a separate field definition). |
| `BRANCH` | `VARCHAR` | 68.94% | Source attribute `BRANCH` (VARCHAR; publisher has not released a separate field definition). |
| `YARDNAME` | `VARCHAR` | 72.36% | Source attribute `YARDNAME` (VARCHAR; publisher has not released a separate field definition). |
| `PASSNGR` | `DOUBLE` | 100.0% | Source attribute `PASSNGR` (INTEGER; publisher has not released a separate field definition). |
| `STRACNET` | `DOUBLE` | 100.0% | Source attribute `STRACNET` (INTEGER; publisher has not released a separate field definition). |
| `TRACKS` | `BIGINT` | 0.0% | Source attribute `TRACKS` (BIGINT; publisher has not released a separate field definition). |
| `NET` | `VARCHAR` | 0.0% | Source attribute `NET` (VARCHAR; publisher has not released a separate field definition). |
| `MILES` | `DOUBLE` | 0.0% | Source attribute `MILES` (DOUBLE; publisher has not released a separate field definition). |
| `KM` | `DOUBLE` | 0.0% | Source attribute `KM` (DOUBLE; publisher has not released a separate field definition). |
| `TIMEZONE` | `VARCHAR` | 4.66% | Source attribute `TIMEZONE` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Stringified `'nan'` values across 11 text columns were converted to `NULL`.

## License & Provenance

- **Producer:** USDOT Bureau of Transportation Statistics (BTS) / FRA
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_North_American_Rail_Network_Lines/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_North_American_Rail_Network_Lines/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `322`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
