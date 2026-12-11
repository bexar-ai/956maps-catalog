# HUD FY2026 Small Area Fair Market Rents (SAFMR) by ZIP — Brownsville-Harlingen MSA

**[Open in data browser](https://956maps.com/#/economy-and-housing/hud-safmr-cameron-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US HUD FY2026 Small Area Fair Market Rents (0BR–4BR rent benchmarks with 90%–110% payment standard ranges) for the Brownsville-Harlingen, TX MSA (CBSA 15180) joined onto Cameron County 2020 Census ZCTA polygons for direct choropleth mapping.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-safmr-cameron-2026/hud-safmr-cameron-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `zip_code` | `VARCHAR` | 0.0% | Source attribute `zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `GEOID` | `VARCHAR` | 0.0% | Source attribute `GEOID` (VARCHAR; publisher has not released a separate field definition). |
| `AREALAND` | `INTEGER` | 0.0% | Source attribute `AREALAND` (INTEGER; publisher has not released a separate field definition). |
| `AREAWATER` | `INTEGER` | 0.0% | Source attribute `AREAWATER` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `hud_area_code` | `VARCHAR` | 0.0% | Source attribute `hud_area_code` (VARCHAR; publisher has not released a separate field definition). |
| `hud_fair_market_rent_area_name` | `VARCHAR` | 0.0% | Source attribute `hud_fair_market_rent_area_name` (VARCHAR; publisher has not released a separate field definition). |
| `safmr_0br` | `BIGINT` | 0.0% | Source attribute `safmr_0br` (BIGINT; publisher has not released a separate field definition). |
| `safmr_0br_-_90%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_0br_-_90%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_0br_-_110%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_0br_-_110%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_1br` | `BIGINT` | 0.0% | Source attribute `safmr_1br` (BIGINT; publisher has not released a separate field definition). |
| `safmr_1br_-_90%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_1br_-_90%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_1br_-_110%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_1br_-_110%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_2br` | `BIGINT` | 0.0% | Source attribute `safmr_2br` (BIGINT; publisher has not released a separate field definition). |
| `safmr_2br_-_90%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_2br_-_90%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_2br_-_110%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_2br_-_110%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_3br` | `BIGINT` | 0.0% | Source attribute `safmr_3br` (BIGINT; publisher has not released a separate field definition). |
| `safmr_3br_-_90%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_3br_-_90%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_3br_-_110%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_3br_-_110%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_4br` | `BIGINT` | 0.0% | Source attribute `safmr_4br` (BIGINT; publisher has not released a separate field definition). |
| `safmr_4br_-_90%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_4br_-_90%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `safmr_4br_-_110%_payment_standard` | `BIGINT` | 0.0% | Source attribute `safmr_4br_-_110%_payment_standard` (BIGINT; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Department of Housing and Urban Development (HUD)
- **Upstream source:** [https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html](https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
