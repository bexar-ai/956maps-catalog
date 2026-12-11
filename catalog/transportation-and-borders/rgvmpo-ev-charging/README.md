# RGVMPO Public EV Charging Stations

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-ev-charging/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

43 regional EV charging stations (19 in Cameron County; owner_type is facility type code like P/LG, not PII).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-ev-charging/rgvmpo-ev-charging.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `access_cod` | `VARCHAR` | 0.0% | Source attribute `access_cod` (VARCHAR; publisher has not released a separate field definition). |
| `access_day` | `VARCHAR` | 42.11% | Source attribute `access_day` (VARCHAR; publisher has not released a separate field definition). |
| `access_det` | `VARCHAR` | 84.21% | Source attribute `access_det` (VARCHAR; publisher has not released a separate field definition). |
| `cards_acce` | `VARCHAR` | 73.68% | Source attribute `cards_acce` (VARCHAR; publisher has not released a separate field definition). |
| `date_last_` | `VARCHAR` | 0.0% | Source attribute `date_last_` (VARCHAR; publisher has not released a separate field definition). |
| `expected_d` | `INTEGER` | 100.0% | Source attribute `expected_d` (VARCHAR; publisher has not released a separate field definition). |
| `fuel_type_` | `VARCHAR` | 0.0% | Source attribute `fuel_type_` (VARCHAR; publisher has not released a separate field definition). |
| `groups_wit` | `VARCHAR` | 0.0% | Source attribute `groups_wit` (VARCHAR; publisher has not released a separate field definition). |
| `id` | `BIGINT` | 0.0% | Source attribute `id` (BIGINT; publisher has not released a separate field definition). |
| `open_date` | `VARCHAR` | 0.0% | Source attribute `open_date` (VARCHAR; publisher has not released a separate field definition). |
| `owner_type` | `VARCHAR` | 15.79% | Source attribute `owner_type` (VARCHAR; publisher has not released a separate field definition). |
| `status_cod` | `VARCHAR` | 0.0% | Source attribute `status_cod` (VARCHAR; publisher has not released a separate field definition). |
| `station_na` | `VARCHAR` | 0.0% | Source attribute `station_na` (VARCHAR; publisher has not released a separate field definition). |
| `station_ph` | `VARCHAR` | 0.0% | Source attribute `station_ph` (VARCHAR; publisher has not released a separate field definition). |
| `updated_at` | `VARCHAR` | 0.0% | Source attribute `updated_at` (VARCHAR; publisher has not released a separate field definition). |
| `facility_t` | `VARCHAR` | 36.84% | Source attribute `facility_t` (VARCHAR; publisher has not released a separate field definition). |
| `geocode_st` | `VARCHAR` | 0.0% | Source attribute `geocode_st` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `intersecti` | `INTEGER` | 100.0% | Source attribute `intersecti` (VARCHAR; publisher has not released a separate field definition). |
| `plus4` | `INTEGER` | 100.0% | Source attribute `plus4` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `street_add` | `VARCHAR` | 0.0% | Source attribute `street_add` (VARCHAR; publisher has not released a separate field definition). |
| `zip` | `VARCHAR` | 0.0% | Source attribute `zip` (VARCHAR; publisher has not released a separate field definition). |
| `EV_Chargin` | `VARCHAR` | 0.0% | Source attribute `EV_Chargin` (VARCHAR; publisher has not released a separate field definition). |
| `bd_blends` | `INTEGER` | 100.0% | Source attribute `bd_blends` (VARCHAR; publisher has not released a separate field definition). |
| `cng_dispen` | `BIGINT` | 0.0% | Source attribute `cng_dispen` (BIGINT; publisher has not released a separate field definition). |
| `cng_fill_t` | `INTEGER` | 100.0% | Source attribute `cng_fill_t` (VARCHAR; publisher has not released a separate field definition). |
| `cng_psi` | `INTEGER` | 100.0% | Source attribute `cng_psi` (VARCHAR; publisher has not released a separate field definition). |
| `cng_renewa` | `INTEGER` | 100.0% | Source attribute `cng_renewa` (VARCHAR; publisher has not released a separate field definition). |
| `cng_total_` | `BIGINT` | 0.0% | Source attribute `cng_total_` (BIGINT; publisher has not released a separate field definition). |
| `cng_total1` | `BIGINT` | 0.0% | Source attribute `cng_total1` (BIGINT; publisher has not released a separate field definition). |
| `cng_vehicl` | `INTEGER` | 100.0% | Source attribute `cng_vehicl` (VARCHAR; publisher has not released a separate field definition). |
| `e85_blende` | `BIGINT` | 0.0% | Source attribute `e85_blende` (BIGINT; publisher has not released a separate field definition). |
| `e85_other_` | `INTEGER` | 100.0% | Source attribute `e85_other_` (VARCHAR; publisher has not released a separate field definition). |
| `ev_connect` | `VARCHAR` | 0.0% | Source attribute `ev_connect` (VARCHAR; publisher has not released a separate field definition). |
| `ev_conne_1` | `BIGINT` | 0.0% | Source attribute `ev_conne_1` (BIGINT; publisher has not released a separate field definition). |
| `ev_dc_fast` | `BIGINT` | 0.0% | Source attribute `ev_dc_fast` (BIGINT; publisher has not released a separate field definition). |
| `ev_level1_` | `BIGINT` | 0.0% | Source attribute `ev_level1_` (BIGINT; publisher has not released a separate field definition). |
| `ev_level2_` | `BIGINT` | 0.0% | Source attribute `ev_level2_` (BIGINT; publisher has not released a separate field definition). |
| `ev_network` | `VARCHAR` | 0.0% | Source attribute `ev_network` (VARCHAR; publisher has not released a separate field definition). |
| `ev_netwo_1` | `VARCHAR` | 10.53% | Source attribute `ev_netwo_1` (VARCHAR; publisher has not released a separate field definition). |
| `ev_other_e` | `INTEGER` | 100.0% | Source attribute `ev_other_e` (VARCHAR; publisher has not released a separate field definition). |
| `ev_pricing` | `VARCHAR` | 52.63% | Source attribute `ev_pricing` (VARCHAR; publisher has not released a separate field definition). |
| `ev_renewab` | `INTEGER` | 100.0% | Source attribute `ev_renewab` (VARCHAR; publisher has not released a separate field definition). |
| `hy_is_reta` | `BIGINT` | 0.0% | Source attribute `hy_is_reta` (BIGINT; publisher has not released a separate field definition). |
| `hy_pressur` | `INTEGER` | 100.0% | Source attribute `hy_pressur` (VARCHAR; publisher has not released a separate field definition). |
| `hy_standar` | `INTEGER` | 100.0% | Source attribute `hy_standar` (VARCHAR; publisher has not released a separate field definition). |
| `hy_status_` | `INTEGER` | 100.0% | Source attribute `hy_status_` (VARCHAR; publisher has not released a separate field definition). |
| `lng_renewa` | `INTEGER` | 100.0% | Source attribute `lng_renewa` (VARCHAR; publisher has not released a separate field definition). |
| `lng_vehicl` | `INTEGER` | 100.0% | Source attribute `lng_vehicl` (VARCHAR; publisher has not released a separate field definition). |
| `lpg_primar` | `BIGINT` | 0.0% | Source attribute `lpg_primar` (BIGINT; publisher has not released a separate field definition). |
| `lpg_nozzle` | `INTEGER` | 100.0% | Source attribute `lpg_nozzle` (VARCHAR; publisher has not released a separate field definition). |
| `ng_fill_ty` | `INTEGER` | 100.0% | Source attribute `ng_fill_ty` (VARCHAR; publisher has not released a separate field definition). |
| `ng_psi` | `INTEGER` | 100.0% | Source attribute `ng_psi` (VARCHAR; publisher has not released a separate field definition). |
| `ng_vehicle` | `INTEGER` | 100.0% | Source attribute `ng_vehicle` (VARCHAR; publisher has not released a separate field definition). |
| `access_d_1` | `INTEGER` | 100.0% | Source attribute `access_d_1` (VARCHAR; publisher has not released a separate field definition). |
| `intersec_1` | `INTEGER` | 100.0% | Source attribute `intersec_1` (VARCHAR; publisher has not released a separate field definition). |
| `bd_blends_` | `INTEGER` | 100.0% | Source attribute `bd_blends_` (VARCHAR; publisher has not released a separate field definition). |
| `groups_w_1` | `VARCHAR` | 0.0% | Source attribute `groups_w_1` (VARCHAR; publisher has not released a separate field definition). |
| `ev_prici_1` | `INTEGER` | 100.0% | Source attribute `ev_prici_1` (VARCHAR; publisher has not released a separate field definition). |
| `federal_ag` | `INTEGER` | 100.0% | Source attribute `federal_ag` (VARCHAR; publisher has not released a separate field definition). |
| `ev_netwo_2` | `VARCHAR` | 84.21% | Source attribute `ev_netwo_2` (VARCHAR; publisher has not released a separate field definition). |
| `F_list__` | `INTEGER` | 100.0% | Source attribute `F_list__` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / U.S. DOE AFDC
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/EV_Charging_Station/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/EV_Charging_Station/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `19`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
