# BTS International Border Crossing Entry Data — Brownsville & Progreso POEs (1996–2026)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/bts-cameron-border-crossings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Monthly US Bureau of Transportation Statistics (BTS / CBP) inbound international border crossing counts (1996–2026) at the Brownsville Port of Entry (which includes Gateway, B&M, Veterans/Los Tomates, and Free Trade/Los Indios international bridges) and neighboring Progreso Port of Entry, broken out by trucks, trains, rail/truck containers, buses, personal vehicles, passengers, and pedestrians.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-cameron-border-crossings/bts-cameron-border-crossings.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `port_name` | `VARCHAR` | 0.0% | CBP Port of Entry name (Brownsville or Progreso) (source field `port_name`). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `port_code` | `VARCHAR` | 0.0% | CBP Port of Entry code (2301=Brownsville, 2309=Progreso) (source field `port_code`). |
| `border` | `VARCHAR` | 0.0% | Source attribute `border` (VARCHAR; publisher has not released a separate field definition). |
| `date` | `TIMESTAMP` | 0.0% | Monthly observation date (source field `date`). |
| `measure` | `VARCHAR` | 0.0% | Crossing mode (Personal Vehicle Passengers, Personal Vehicles, Pedestrians, Trucks, Trains, Buses, etc.) (source field `measure`). |
| `value` | `BIGINT` | 0.0% | Monthly inbound crossing count (source field `value`). |
| `latitude` | `DOUBLE` | 0.0% | Source attribute `latitude` (DOUBLE; publisher has not released a separate field definition). |
| `longitude` | `DOUBLE` | 0.0% | Source attribute `longitude` (DOUBLE; publisher has not released a separate field definition). |
| `year` | `BIGINT` | 0.0% | Source attribute `year` (BIGINT; publisher has not released a separate field definition). |
| `month` | `BIGINT` | 0.0% | Source attribute `month` (BIGINT; publisher has not released a separate field definition). |

## Known Upstream Notes

- Includes 2,466 of 5,297 rows (46.6%) for the Progreso port of entry (`port_code = '2309'`, located just west of Cameron County in Hidalgo County) as part of the lower Rio Grande Valley crossing corridor. Published as a tabular monthly time series with `latitude`/`longitude` columns.

## License & Provenance

- **Producer:** US Bureau of Transportation Statistics (BTS / CBP)
- **Upstream source:** [https://data.transportation.gov/Research-and-Statistics/Border-Crossing-Entry-Data/keg4-3bc2](https://data.transportation.gov/Research-and-Statistics/Border-Crossing-Entry-Data/keg4-3bc2)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
