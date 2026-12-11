# Cameron County Voting Precincts (2026)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-voting-precincts-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

103 official 2026 election voting precincts (VTDs) with 2020 population and VAP.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2026/cameron-voting-precincts-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `BIGINT` | 0.0% | Source attribute `ID` (BIGINT; publisher has not released a separate field definition). |
| `CC_Electio` | `VARCHAR` | 0.0% | Source attribute `CC_Electio` (VARCHAR; publisher has not released a separate field definition). |
| `VTD` | `BIGINT` | 0.0% | Source attribute `VTD` (BIGINT; publisher has not released a separate field definition). |
| `VTDs` | `VARCHAR` | 0.0% | Source attribute `VTDs` (VARCHAR; publisher has not released a separate field definition). |
| `Pop_2020` | `BIGINT` | 0.0% | Source attribute `Pop_2020` (BIGINT; publisher has not released a separate field definition). |
| `Elect_Pop_` | `BIGINT` | 0.0% | Source attribute `Elect_Pop_` (BIGINT; publisher has not released a separate field definition). |
| `VAP_Pop_20` | `BIGINT` | 0.0% | Source attribute `VAP_Pop_20` (BIGINT; publisher has not released a separate field definition). |
| `VAP_Elec_P` | `BIGINT` | 0.0% | Source attribute `VAP_Elec_P` (BIGINT; publisher has not released a separate field definition). |
| `Acres` | `BIGINT` | 0.0% | Source attribute `Acres` (BIGINT; publisher has not released a separate field definition). |
| `SqMi` | `BIGINT` | 0.0% | Source attribute `SqMi` (BIGINT; publisher has not released a separate field definition). |
| `VoterLines` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `VoterLines` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `DrawnBy` | `VARCHAR` | 0.0% | Source attribute `DrawnBy` (VARCHAR; publisher has not released a separate field definition). |
| `ModifiedDa` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `ModifiedDa` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `auxiliary_` | `DOUBLE` | 0.0% | Source attribute `auxiliary_` (DOUBLE; publisher has not released a separate field definition). |
| `auxiliar_1` | `DOUBLE` | 0.0% | Source attribute `auxiliar_1` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |


## Known Upstream Notes

- 2026 boundary vintage (102 voting precincts keyed on `VTD` / `VTDs`), adding VTD `102` (`Pop_2020 = 12,415`, ~28 sq mi) relative to the 101-precinct 2024 vintage (`cameron-voting-precincts-2024`, keyed on `VoterTabul`/`precinct_num`). Use `cameron-voting-precincts-2024` when joining to November 2024 precinct election returns.

## License & Provenance

- **Producer:** Cameron County Elections Department GIS
- **Upstream source:** [https://services9.arcgis.com/byXYHjatA0mFFDHk/arcgis/rest/services/2026_Precincts/FeatureServer/0](https://services9.arcgis.com/byXYHjatA0mFFDHk/arcgis/rest/services/2026_Precincts/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `102`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
