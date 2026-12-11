# Cameron County 2024 General Election Precinct Results (Spatial Choropleth)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-elections-2024-precincts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

November 2024 General Election precinct-level returns for Cameron County, Texas (President, U.S. Senate, and U.S. House District 34) from the MIT Election Data + Science Lab (Harvard Dataverse) joined onto Cameron County's 101 official voting precinct polygons. Captures Cameron County's historic 2024 presidential shift across all 101 precincts.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-elections-2024-precincts/cameron-elections-2024-precincts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `VoterTabul` | `INTEGER` | 0.0% | Source attribute `VoterTabul` (INTEGER; publisher has not released a separate field definition). |
| `precinct_num` | `BIGINT` | 0.0% | Voting precinct integer identifier (1-101) (source field `precinct_num`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `pres_rep_votes` | `DOUBLE` | 0.0% | 2024 Presidential Republican (Donald J. Trump) votes (source field `pres_rep_votes`). |
| `pres_dem_votes` | `DOUBLE` | 0.0% | 2024 Presidential Democratic (Kamala D. Harris) votes (source field `pres_dem_votes`). |
| `pres_other_votes` | `DOUBLE` | 0.0% | 2024 Presidential third-party/write-in votes (source field `pres_other_votes`). |
| `pres_total_votes` | `DOUBLE` | 0.0% | 2024 Presidential total votes cast in precinct (source field `pres_total_votes`). |
| `pres_rep_pct` | `DOUBLE` | 0.0% | 2024 Presidential Republican vote share (%) (source field `pres_rep_pct`). |
| `pres_dem_pct` | `DOUBLE` | 0.0% | 2024 Presidential Democratic vote share (%) (source field `pres_dem_pct`). |
| `pres_margin_r_minus_d_pct` | `DOUBLE` | 0.0% | 2024 Presidential partisan margin (Republican % minus Democratic %) (source field `pres_margin_r_minus_d_pct`). |
| `sen_rep_votes` | `DOUBLE` | 0.0% | 2024 U.S. Senate Republican (Ted Cruz) votes (source field `sen_rep_votes`). |
| `sen_dem_votes` | `DOUBLE` | 0.0% | 2024 U.S. Senate Democratic (Colin Allred) votes (source field `sen_dem_votes`). |
| `sen_other_votes` | `DOUBLE` | 0.0% | 2024 U.S. Senate third-party/write-in votes (Ted Brown, Libertarian, and write-ins) (source field `sen_other_votes`). |
| `sen_total_votes` | `DOUBLE` | 0.0% | 2024 U.S. Senate total votes cast in precinct (source field `sen_total_votes`). |
| `sen_rep_pct` | `DOUBLE` | 0.0% | 2024 U.S. Senate Republican vote share (%) (source field `sen_rep_pct`). |
| `sen_dem_pct` | `DOUBLE` | 0.0% | 2024 U.S. Senate Democratic vote share (%) (source field `sen_dem_pct`). |
| `sen_margin_r_minus_d_pct` | `DOUBLE` | 0.0% | 2024 U.S. Senate partisan margin (Republican % minus Democratic %) (source field `sen_margin_r_minus_d_pct`). |
| `house_rep_votes` | `DOUBLE` | 0.0% | 2024 U.S. House Republican votes (source field `house_rep_votes`). |
| `house_dem_votes` | `DOUBLE` | 0.0% | 2024 U.S. House Democratic votes (source field `house_dem_votes`). |
| `house_other_votes` | `DOUBLE` | 0.0% | 2024 U.S. House (TX-34) third-party/write-in votes (source field `house_other_votes`). |
| `house_total_votes` | `DOUBLE` | 0.0% | 2024 U.S. House (TX-34) total votes cast in precinct (source field `house_total_votes`). |
| `house_rep_pct` | `DOUBLE` | 0.0% | 2024 U.S. House (TX-34) Republican (Mayra Flores) vote share (%) (source field `house_rep_pct`). |
| `house_dem_pct` | `DOUBLE` | 0.0% | 2024 U.S. House (TX-34) Democratic (Vicente Gonzalez) vote share (%) (source field `house_dem_pct`). |
| `house_margin_r_minus_d_pct` | `DOUBLE` | 0.0% | 2024 U.S. House (TX-34) partisan margin (Republican % minus Democratic %) (source field `house_margin_r_minus_d_pct`). |
| `pres_winner` | `VARCHAR` | 0.0% | 2024 Presidential plurality winner in precinct (source field `pres_winner`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- MEDSL 2024 Texas precinct identifiers use Texas county code prefix `31` + 4-digit precinct (`310001`–`310101`), matched 101/101 to Cameron County `precinct_num` (`1`–`101`).
- Countywide totals match the official November 5, 2024 Cameron County canvass: President 60,991 Trump (52.44%) / 54,258 Harris (46.65%) / 1,060 Other (116,309 total; 64 R / 37 D precincts); U.S. Senate 53,391 Cruz / 58,330 Allred / 2,778 Other (114,499 total); U.S. House TX-34 56,879 Flores / 57,424 Gonzalez (114,303 total).
- Uses the 2024 101-precinct boundary vintage (`VoterTabul`/`precinct_num`); compare with `cameron-voting-precincts-2026` which adds VTD 102 (102 precincts keyed on `VTD`/`VTDs`).

## License & Provenance

- **Producer:** MIT Election Data + Science Lab & Cameron County GIS
- **Upstream source:** [https://doi.org/10.7910/DVN/NYTPDU](https://doi.org/10.7910/DVN/NYTPDU)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
