# Cameron County Official Voting Precincts (2024 — 101 Precincts)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-voting-precincts-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official Cameron County GIS voting precinct boundaries (101 precincts keyed on VoterTabul / precinct_num) matching the November 2024 General Election precinct tabulation.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2024/cameron-voting-precincts-2024.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `VoterTabul` | `INTEGER` | 0.0% | Source attribute `VoterTabul` (INTEGER; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `precinct_num` | `BIGINT` | 0.0% | Normalized integer voting precinct number matching 2024 election returns (source field `precinct_num`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |


## Known Upstream Notes

- 2024 boundary vintage (101 voting precincts keyed on `VoterTabul` / `precinct_num` 1–101), which joins 1:1 with `cameron-elections-2024-precincts`. Compare with `cameron-voting-precincts-2026` (102 precincts keyed on `VTD` / `VTDs`, adding VTD 102: `Pop_2020 = 12,415`, ~28 sq mi).

## License & Provenance

- **Producer:** Cameron County GIS
- **Upstream source:** [https://www.cameroncountytx.gov/elections/](https://www.cameroncountytx.gov/elections/)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
