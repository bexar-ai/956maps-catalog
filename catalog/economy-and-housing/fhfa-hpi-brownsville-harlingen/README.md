# FHFA House Price Index (HPI) — Brownsville-Harlingen, TX MSA (15180)

**[Open in data browser](https://956maps.com/#/economy-and-housing/fhfa-hpi-brownsville-harlingen/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Federal Housing Finance Agency (FHFA) quarterly House Price Index (all-transactions and purchase-only, seasonally adjusted and non-seasonally adjusted) for the Brownsville-Harlingen, TX Metropolitan Statistical Area (CBSA 15180).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/fhfa-hpi-brownsville-harlingen/fhfa-hpi-brownsville-harlingen.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `hpi_type` | `VARCHAR` | 0.0% | Source attribute `hpi_type` (VARCHAR; publisher has not released a separate field definition). |
| `hpi_flavor` | `VARCHAR` | 0.0% | Source attribute `hpi_flavor` (VARCHAR; publisher has not released a separate field definition). |
| `frequency` | `VARCHAR` | 0.0% | Source attribute `frequency` (VARCHAR; publisher has not released a separate field definition). |
| `level` | `VARCHAR` | 0.0% | Source attribute `level` (VARCHAR; publisher has not released a separate field definition). |
| `place_name` | `VARCHAR` | 0.0% | Source attribute `place_name` (VARCHAR; publisher has not released a separate field definition). |
| `place_id` | `VARCHAR` | 0.0% | Source attribute `place_id` (VARCHAR; publisher has not released a separate field definition). |
| `yr` | `BIGINT` | 0.0% | Source attribute `yr` (BIGINT; publisher has not released a separate field definition). |
| `period` | `BIGINT` | 0.0% | Source attribute `period` (BIGINT; publisher has not released a separate field definition). |
| `index_nsa` | `DOUBLE` | 0.0% | Source attribute `index_nsa` (DOUBLE; publisher has not released a separate field definition). |
| `index_sa` | `DOUBLE` | 51.85% | Source attribute `index_sa` (DOUBLE; publisher has not released a separate field definition). |
| `rstderr` | `DOUBLE` | 51.85% | Source attribute `rstderr` (DOUBLE; publisher has not released a separate field definition). |
| `note` | `VARCHAR` | 51.85% | Source attribute `note` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Federal Housing Finance Agency (FHFA)
- **Upstream source:** [https://www.fhfa.gov/data/hpi/datasets](https://www.fhfa.gov/data/hpi/datasets)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
