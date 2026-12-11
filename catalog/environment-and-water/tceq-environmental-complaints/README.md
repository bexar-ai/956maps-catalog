# TCEQ Environmental Complaints & Investigations (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-environmental-complaints/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

TCEQ public environmental complaints and field investigation outcomes in Cameron County covering air, water, waste, and industrial nuisance reports (any personal complainant PII fields stripped).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-environmental-complaints/tceq-environmental-complaints.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `incid_track_num` | `VARCHAR` | 0.0% | Source attribute `incid_track_num` (VARCHAR; publisher has not released a separate field definition). |
| `rn` | `VARCHAR` | 0.0% | Source attribute `rn` (VARCHAR; publisher has not released a separate field definition). |
| `reg_ent_name` | `VARCHAR` | 0.0% | Source attribute `reg_ent_name` (VARCHAR; publisher has not released a separate field definition). |
| `incid_rcvd_dt` | `VARCHAR` | 0.0% | Source attribute `incid_rcvd_dt` (VARCHAR; publisher has not released a separate field definition). |
| `num_complaining_num` | `VARCHAR` | 0.0% | Source attribute `num_complaining_num` (VARCHAR; publisher has not released a separate field definition). |
| `inc_status` | `VARCHAR` | 0.0% | Source attribute `inc_status` (VARCHAR; publisher has not released a separate field definition). |
| `incid_status_dt` | `VARCHAR` | 0.0% | Source attribute `incid_status_dt` (VARCHAR; publisher has not released a separate field definition). |
| `media_cd` | `VARCHAR` | 2.35% | Source attribute `media_cd` (VARCHAR; publisher has not released a separate field definition). |
| `pgm_name` | `VARCHAR` | 2.35% | Source attribute `pgm_name` (VARCHAR; publisher has not released a separate field definition). |
| `lvl_num` | `VARCHAR` | 0.0% | Source attribute `lvl_num` (VARCHAR; publisher has not released a separate field definition). |
| `team_assigned` | `VARCHAR` | 6.31% | Source attribute `team_assigned` (VARCHAR; publisher has not released a separate field definition). |
| `desc_txt` | `VARCHAR` | 0.0% | Source attribute `desc_txt` (VARCHAR; publisher has not released a separate field definition). |
| `incid_desc` | `VARCHAR` | 0.31% | Source attribute `incid_desc` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `incid_comment` | `VARCHAR` | 12.5% | Source attribute `incid_comment` (VARCHAR; publisher has not released a separate field definition). |
| `incid_action` | `VARCHAR` | 1.49% | Source attribute `incid_action` (VARCHAR; publisher has not released a separate field definition). |
| `region_for_rn` | `VARCHAR` | 0.0% | Source attribute `region_for_rn` (VARCHAR; publisher has not released a separate field definition). |
| `invest_status` | `VARCHAR` | 0.0% | Source attribute `invest_status` (VARCHAR; publisher has not released a separate field definition). |
| `invest_status_dt` | `VARCHAR` | 0.0% | Source attribute `invest_status_dt` (VARCHAR; publisher has not released a separate field definition). |
| `start_dt` | `VARCHAR` | 69.93% | Source attribute `start_dt` (VARCHAR; publisher has not released a separate field definition). |
| `end_dt` | `VARCHAR` | 85.33% | Source attribute `end_dt` (VARCHAR; publisher has not released a separate field definition). |
| `invest_num` | `VARCHAR` | 0.0% | Source attribute `invest_num` (VARCHAR; publisher has not released a separate field definition). |
| `naics_cd` | `VARCHAR` | 63.92% | Source attribute `naics_cd` (VARCHAR; publisher has not released a separate field definition). |
| `notice_type` | `VARCHAR` | 64.23% | Source attribute `notice_type` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/tdzs-qqjn](https://data.texas.gov/resource/tdzs-qqjn)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** `1,616`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Privacy & Data Quality Notes

- **PII redaction:** Scrubbed 57 phone numbers across free-text investigation narratives (`incid_desc`, `incid_comment`, `incid_action`) with `[redacted]`.
