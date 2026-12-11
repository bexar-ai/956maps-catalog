# TCEQ Emergency Response & Industrial Spill Incidents (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-emergency-spills/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Complete TCEQ Emergency Response and industrial/chemical spill incident reports in Cameron County (stored as tabular Parquet so all records—including both geocoded and non-geocoded historical incidents—are preserved without dropping rows). Use `lat_dec_coord_num` and `long_dec_coord_num` with DuckDB `ST_Point` for spatial analysis of geocoded spills.

## Units & Domain Notes

`lat_dec_coord_num` and `long_dec_coord_num` are WGS84 decimal degrees where populated (~128 geocoded rows); `amt_num` is reported release quantity.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-emergency-spills/tceq-emergency-spills.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `cn` | `VARCHAR` | 11.3% | Source attribute `cn` (VARCHAR; publisher has not released a separate field definition). |
| `princ_name` | `VARCHAR` | 11.3% | Source attribute `princ_name` (VARCHAR; publisher has not released a separate field definition). |
| `rn` | `VARCHAR` | 0.0% | Source attribute `rn` (VARCHAR; publisher has not released a separate field definition). |
| `reg_ent_name` | `VARCHAR` | 0.0% | Source attribute `reg_ent_name` (VARCHAR; publisher has not released a separate field definition). |
| `phys_loc_desc_txt` | `VARCHAR` | 44.71% | Source attribute `phys_loc_desc_txt` (VARCHAR; publisher has not released a separate field definition). |
| `loc_cnty_name` | `VARCHAR` | 0.0% | Source attribute `loc_cnty_name` (VARCHAR; publisher has not released a separate field definition). |
| `incid_track_num` | `VARCHAR` | 0.0% | Source attribute `incid_track_num` (VARCHAR; publisher has not released a separate field definition). |
| `status_cd` | `VARCHAR` | 0.0% | Source attribute `status_cd` (VARCHAR; publisher has not released a separate field definition). |
| `start_dt` | `VARCHAR` | 6.97% | Source attribute `start_dt` (VARCHAR; publisher has not released a separate field definition). |
| `rcvd_dt` | `VARCHAR` | 0.0% | Source attribute `rcvd_dt` (VARCHAR; publisher has not released a separate field definition). |
| `status_dt` | `VARCHAR` | 0.0% | Source attribute `status_dt` (VARCHAR; publisher has not released a separate field definition). |
| `media_name` | `VARCHAR` | 0.0% | Source attribute `media_name` (VARCHAR; publisher has not released a separate field definition). |
| `source` | `VARCHAR` | 6.25% | Source attribute `source` (VARCHAR; publisher has not released a separate field definition). |
| `material_name` | `VARCHAR` | 12.74% | Source attribute `material_name` (VARCHAR; publisher has not released a separate field definition). |
| `amt_num` | `DOUBLE` | 12.74% | Source attribute `amt_num` (DOUBLE; publisher has not released a separate field definition). |
| `uom_cd` | `VARCHAR` | 37.74% | Source attribute `uom_cd` (VARCHAR; publisher has not released a separate field definition). |
| `clas_cd` | `VARCHAR` | 12.74% | Source attribute `clas_cd` (VARCHAR; publisher has not released a separate field definition). |
| `incident_effect` | `VARCHAR` | 7.45% | Source attribute `incident_effect` (VARCHAR; publisher has not released a separate field definition). |
| `incident_nature` | `VARCHAR` | 0.0% | Source attribute `incident_nature` (VARCHAR; publisher has not released a separate field definition). |
| `comments` | `VARCHAR` | 25.72% | Source attribute `comments` (VARCHAR; publisher has not released a separate field definition). |
| `action` | `VARCHAR` | 2.16% | Source attribute `action` (VARCHAR; publisher has not released a separate field definition). |
| `description` | `VARCHAR` | 1.2% | Source attribute `description` (VARCHAR; publisher has not released a separate field definition). |
| `inv_num` | `VARCHAR` | 51.92% | Source attribute `inv_num` (VARCHAR; publisher has not released a separate field definition). |
| `tnrcc_region_name` | `VARCHAR` | 0.0% | Source attribute `tnrcc_region_name` (VARCHAR; publisher has not released a separate field definition). |
| `loc_zip_txt` | `VARCHAR` | 29.33% | Source attribute `loc_zip_txt` (VARCHAR; publisher has not released a separate field definition). |
| `deliv_txt` | `VARCHAR` | 66.35% | Source attribute `deliv_txt` (VARCHAR; publisher has not released a separate field definition). |
| `usps_state_cd` | `VARCHAR` | 66.35% | Source attribute `usps_state_cd` (VARCHAR; publisher has not released a separate field definition). |
| `zip_plus4_cd` | `VARCHAR` | 68.03% | Source attribute `zip_plus4_cd` (VARCHAR; publisher has not released a separate field definition). |
| `rcv_wtr_body_txt` | `VARCHAR` | 24.04% | Source attribute `rcv_wtr_body_txt` (VARCHAR; publisher has not released a separate field definition). |
| `near_city_name` | `VARCHAR` | 31.49% | Source attribute `near_city_name` (VARCHAR; publisher has not released a separate field definition). |
| `lat_dec_coord_num` | `DOUBLE` | 68.03% | Source attribute `lat_dec_coord_num` (DOUBLE; publisher has not released a separate field definition). |
| `long_dec_coord_num` | `DOUBLE` | 68.03% | Source attribute `long_dec_coord_num` (DOUBLE; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/xagr-a3x2](https://data.texas.gov/resource/xagr-a3x2)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** `416`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Privacy & Data Quality Notes

- **PII redaction:** Scrubbed 63 phone numbers across free-text narrative fields (`comments`, `action`, `description`) with `[redacted]`.
- **Erroneous upstream coordinates:** Nulled 6 out-of-county coordinate pairs from TCEQ (3 at TCEQ Austin HQ, 2 in the Gulf of Mexico, 1 offshore Mexico).
