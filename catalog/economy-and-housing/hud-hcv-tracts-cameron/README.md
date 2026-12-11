# HUD Housing Choice Vouchers (Section 8) by Census Tract (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/hud-hcv-tracts-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US HUD Housing Choice Voucher (Section 8) household counts and share of renter-occupied units across 121 Census tracts in Cameron County, Texas.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-hcv-tracts-cameron/hud-hcv-tracts-cameron.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `GEOID` | `VARCHAR` | 0.0% | Source attribute `GEOID` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `TRACT` | `VARCHAR` | 0.0% | Source attribute `TRACT` (VARCHAR; publisher has not released a separate field definition). |
| `HCV_PUBLIC` | `DOUBLE` | 47.11% | Source attribute `HCV_PUBLIC` (DOUBLE; publisher has not released a separate field definition). |
| `HCV_PUBLIC_PCT` | `DOUBLE` | 47.11% | Source attribute `HCV_PUBLIC_PCT` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Dropped 2 100%-null upstream columns (`EACODE, EANAME`) to reduce schema bloat.
- Covers 121 of 122 Cameron County 2020 Census tracts (excludes open-water tract `48061990000`).

## License & Provenance

- **Producer:** US Department of Housing and Urban Development (HUD)
- **Upstream source:** [https://hudgis-hud.opendata.arcgis.com/](https://hudgis-hud.opendata.arcgis.com/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
