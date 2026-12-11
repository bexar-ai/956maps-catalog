# USGS U.S. Wind Turbine Database (USWTDB) — Cameron County & Border Wind Corridor

**[Open in data browser](https://956maps.com/#/starbase-and-energy/uswtdb-wind-turbines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Individual utility-scale wind turbines from the USGS U.S. Wind Turbine Database (USWTDB) across Cameron County and the adjacent Willacy/Hidalgo ERCOT wind corridor, with manufacturer, model, hub height, rotor diameter, tip height, capacity, and EIA plant ID. Filter `in_cameron_county = true` (`t_fips = '48061'`) for exact Cameron County turbines (258 turbines across Cameron, La Chalupa, Palmas Altas, San Roman, Los Vientos, and Raymond projects).

## Units & Domain Notes

Turbine dimensions (`t_hh` hub height, `t_rd` rotor diameter, `t_ttlh` total tip height) are in **meters**; individual turbine capacity (`t_cap`) is in **kilowatts (kW)**; project capacity (`p_cap`) is in **megawatts (MW)**.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/uswtdb-wind-turbines/uswtdb-wind-turbines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `case_id` | `BIGINT` | 0.0% | Source attribute `case_id` (BIGINT; publisher has not released a separate field definition). |
| `faa_ors` | `VARCHAR` | 0.0% | Source attribute `faa_ors` (VARCHAR; publisher has not released a separate field definition). |
| `faa_asn` | `VARCHAR` | 0.0% | Source attribute `faa_asn` (VARCHAR; publisher has not released a separate field definition). |
| `usgs_pr_id` | `BIGINT` | 67.17% | Source attribute `usgs_pr_id` (BIGINT; publisher has not released a separate field definition). |
| `eia_id` | `BIGINT` | 3.9% | Source attribute `eia_id` (BIGINT; publisher has not released a separate field definition). |
| `t_state` | `VARCHAR` | 0.0% | Source attribute `t_state` (VARCHAR; publisher has not released a separate field definition). |
| `t_county` | `VARCHAR` | 0.0% | Source attribute `t_county` (VARCHAR; publisher has not released a separate field definition). |
| `t_fips` | `VARCHAR` | 0.0% | 5-digit county FIPS code (`48061` = Cameron County, TX). |
| `p_name` | `VARCHAR` | 0.0% | Source attribute `p_name` (VARCHAR; publisher has not released a separate field definition). |
| `p_year` | `BIGINT` | 0.0% | Source attribute `p_year` (BIGINT; publisher has not released a separate field definition). |
| `p_tnum` | `BIGINT` | 0.0% | Source attribute `p_tnum` (BIGINT; publisher has not released a separate field definition). |
| `p_cap` | `DOUBLE` | 2.64% | Wind farm project capacity in **megawatts (MW)**. |
| `t_manu` | `VARCHAR` | 0.0% | Source attribute `t_manu` (VARCHAR; publisher has not released a separate field definition). |
| `t_model` | `VARCHAR` | 0.0% | Source attribute `t_model` (VARCHAR; publisher has not released a separate field definition). |
| `t_cap` | `BIGINT` | 2.64% | Turbine rated capacity in **kilowatts (kW)**. |
| `t_hh` | `DOUBLE` | 2.64% | Turbine hub height in **meters**. |
| `t_rd` | `BIGINT` | 2.64% | Turbine rotor diameter in **meters**. |
| `t_rsa` | `DOUBLE` | 2.64% | Source attribute `t_rsa` (DOUBLE; publisher has not released a separate field definition). |
| `t_ttlh` | `DOUBLE` | 2.64% | Turbine total height from ground to blade tip in **meters**. |
| `t_retrofit` | `BIGINT` | 0.0% | Source attribute `t_retrofit` (BIGINT; publisher has not released a separate field definition). |
| `t_retro_yr` | `BIGINT` | 100.0% | Source attribute `t_retro_yr` (BIGINT; publisher has not released a separate field definition). |
| `t_offshore` | `BIGINT` | 0.0% | Source attribute `t_offshore` (BIGINT; publisher has not released a separate field definition). |
| `t_conf_atr` | `BIGINT` | 0.0% | Source attribute `t_conf_atr` (BIGINT; publisher has not released a separate field definition). |
| `t_conf_loc` | `BIGINT` | 0.0% | Source attribute `t_conf_loc` (BIGINT; publisher has not released a separate field definition). |
| `t_img_date` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `t_img_date` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `t_img_src` | `VARCHAR` | 0.0% | Source attribute `t_img_src` (VARCHAR; publisher has not released a separate field definition). |
| `xlong` | `DOUBLE` | 0.0% | Source attribute `xlong` (DOUBLE; publisher has not released a separate field definition). |
| `ylat` | `DOUBLE` | 0.0% | Source attribute `ylat` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `in_cameron_county` | `BOOLEAN` | 0.0% | Boolean flag: `true` for exact Cameron County (`t_fips = '48061'`), `false` for adjacent county turbines in padded bbox. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- USWTDB `-9999` missing-value sentinels across 9 numeric columns (`usgs_pr_id`, `eia_id`, `p_cap`, `t_cap`, `t_hh`, `t_rd`, `t_rsa`, `t_ttlh`, `t_retro_yr`) were converted to `NULL` so aggregations are not skewed negative.
- This regional corridor extract includes `795` turbines across the Cameron/Willacy/Hidalgo wind belt; filter `WHERE in_cameron_county = TRUE` (`258` turbines) for strictly Cameron County counts (`537` lie in adjacent Willacy and Hidalgo counties).

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS) / ACP / LBNL
- **Upstream source:** [https://energy.usgs.gov/uswtdb/](https://energy.usgs.gov/uswtdb/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `795`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
