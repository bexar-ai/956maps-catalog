# TEA Public & Charter School Campuses with 2025 A–F Ratings (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/tea-cameron-schools/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

160 public ISD and open-enrollment charter school campuses physically located in Cameron County, Texas (132 ISD campuses + 28 charter campuses), joined 100% (160/160) to official SY 2024–2025 TEA A–F accountability ratings and domain scores.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-schools/tea-cameron-schools.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `id` | `VARCHAR` | 0.0% | Source attribute `id` (VARCHAR; publisher has not released a separate field definition). |
| `district_name` | `VARCHAR` | 0.0% | Source attribute `district_name` (VARCHAR; publisher has not released a separate field definition). |
| `entity_cd` | `VARCHAR` | 0.0% | Source attribute `entity_cd` (VARCHAR; publisher has not released a separate field definition). |
| `campus_type` | `VARCHAR` | 0.0% | Source attribute `campus_type` (VARCHAR; publisher has not released a separate field definition). |
| `low_grade` | `VARCHAR` | 0.0% | Source attribute `low_grade` (VARCHAR; publisher has not released a separate field definition). |
| `high_grade` | `VARCHAR` | 0.0% | Source attribute `high_grade` (VARCHAR; publisher has not released a separate field definition). |
| `name` | `VARCHAR` | 0.0% | Source attribute `name` (VARCHAR; publisher has not released a separate field definition). |
| `website` | `VARCHAR` | 18.12% | Source attribute `website` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `latitude` | `DOUBLE` | 0.0% | Source attribute `latitude` (DOUBLE; publisher has not released a separate field definition). |
| `longitude` | `DOUBLE` | 0.0% | Source attribute `longitude` (DOUBLE; publisher has not released a separate field definition). |
| `legacy_gis_rating_cd` | `VARCHAR` | 0.0% | Prior-year accountability rating code carried in TEA's upstream GIS FeatureServer (`rating_cd`); see `tea_2025_overall_rating` for SY 2024–2025. |
| `legacy_gis_rating` | `VARCHAR` | 0.0% | Prior-year accountability rating carried in TEA's upstream GIS FeatureServer (`rating`); kept under an explicit legacy name because it disagrees with `tea_2025_overall_rating` on ~38% of campuses. Always use `tea_2025_overall_rating` for SY 2024–2025 analysis. |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `tea_2025_overall_rating` | `VARCHAR` | 0.0% | TEA SY 2024–2025 overall A–F accountability letter grade (source field `tea_2025_overall_rating`). |
| `tea_2025_overall_score` | `DOUBLE` | 6.88% | TEA SY 2024–2025 overall numeric accountability score (0–100) (source field `tea_2025_overall_score`). |
| `tea_2025_student_achievement_rating` | `VARCHAR` | 0.0% | Source attribute `tea_2025_student_achievement_rating` (VARCHAR; publisher has not released a separate field definition). |
| `tea_2025_student_achievement_score` | `DOUBLE` | 8.12% | Source attribute `tea_2025_student_achievement_score` (DOUBLE; publisher has not released a separate field definition). |
| `tea_2025_school_progress_rating` | `VARCHAR` | 0.0% | Source attribute `tea_2025_school_progress_rating` (VARCHAR; publisher has not released a separate field definition). |
| `tea_2025_school_progress_score` | `DOUBLE` | 8.12% | Source attribute `tea_2025_school_progress_score` (DOUBLE; publisher has not released a separate field definition). |
| `tea_2025_closing_the_gaps_rating` | `VARCHAR` | 0.0% | Source attribute `tea_2025_closing_the_gaps_rating` (VARCHAR; publisher has not released a separate field definition). |
| `tea_2025_closing_the_gaps_score` | `DOUBLE` | 8.75% | Source attribute `tea_2025_closing_the_gaps_score` (DOUBLE; publisher has not released a separate field definition). |
| `tea_2025_number_of_students` | `BIGINT` | 0.0% | SY 2024–2025 campus student enrollment (integer) from TEA accountability release. |
| `tea_2025_economically_disadvantaged` | `DOUBLE` | 0.0% | SY 2024–2025 share of economically disadvantaged students as a 0–1 proportion (`DOUBLE`). |
| `tea_2025_eb_el_students` | `DOUBLE` | 0.0% | SY 2024–2025 share of Emergent Bilingual / English Learner students as a 0–1 proportion (`DOUBLE`). |
| `tea_2025_charter` | `VARCHAR` | 0.0% | Source attribute `tea_2025_charter` (VARCHAR; publisher has not released a separate field definition). |
| `tea_2025_grades_served` | `VARCHAR` | 0.0% | Source attribute `tea_2025_grades_served` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Removed 9 mixed-in district headquarters records (`entity_cd = 'D'`) so this layer contains strictly school campuses (`entity_cd = 'C'`, 160 rows).
- Restored SY 2024–2025 TEA accountability joins for all 28 Cameron County charter campuses (IDEA, Jubilee, Harmony, RYSS, Triumph, Premier, Horizon Montessori, Promesa, TexasWorks) and Driscoll ISD's San Benito center (`178905103`), achieving 160/160 (100%) match coverage.
- 11 campuses carry TEA's official `'Not Rated'` / `'Not Rated: Senate Bill 1365'` designation (e.g., new, small, paired, or alternative campuses such as TexasWorks - Brownsville) with `NULL` numeric `tea_2025_overall_score`.
- Renamed the upstream GIS FeatureServer's stale prior-year `rating`/`rating_cd` columns to `legacy_gis_rating`/`legacy_gis_rating_cd` to prevent confusion with `tea_2025_overall_rating`.
- 13 campuses present in `tea-cameron-accountability-2025` do not appear in this Cameron County spatial layer: 5 South Texas ISD (`031916`) campuses physically located in Hidalgo County (Edinburg/Mercedes) plus 8 online/JJAEP/new campuses absent from TEA's GIS FeatureServer.

## License & Provenance

- **Producer:** Texas Education Agency (TEA)
- **Upstream source:** [https://schoolsdata2-tea-texas.opendata.arcgis.com/](https://schoolsdata2-tea-texas.opendata.arcgis.com/)
- **License:** `other` ([Terms of Use](https://tea.texas.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
