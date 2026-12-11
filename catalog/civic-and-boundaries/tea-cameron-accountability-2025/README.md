# TEA Statewide A–F School & District Accountability Ratings (SY 2024–2025, Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/tea-cameron-accountability-2025/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Education Agency (TEA) 2024–2025 A–F accountability ratings and domain scores for 10 Cameron County ISDs and 173 public and open-enrollment charter campuses (28 charter campuses including IDEA Public Schools, Jubilee Academies, Harmony Public Schools, Raul Yzaguirre Schools for Success, Triumph Public High Schools, Premier High Schools, Horizon Montessori, Valere/Promesa, and TexasWorks).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-accountability-2025/tea-cameron-accountability-2025.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `district_number` | `VARCHAR` | 0.0% | Source attribute `district_number` (VARCHAR; publisher has not released a separate field definition). |
| `district` | `VARCHAR` | 0.0% | Source attribute `district` (VARCHAR; publisher has not released a separate field definition). |
| `region` | `VARCHAR` | 0.0% | Source attribute `region` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Headquarters county of the school district or charter LEA in TEA's statewide file (e.g., `CAMERON` for local ISDs, `HIDALGO`/`BEXAR`/`HARRIS` for out-of-county charter operators with campuses physically located in Cameron County). |
| `school_type` | `VARCHAR` | 0.0% | Source attribute `school_type` (VARCHAR; publisher has not released a separate field definition). |
| `alternative_education` | `VARCHAR` | 0.0% | Source attribute `alternative_education` (VARCHAR; publisher has not released a separate field definition). |
| `charter` | `VARCHAR` | 0.0% | Source attribute `charter` (VARCHAR; publisher has not released a separate field definition). |
| `number_of_students` | `BIGINT` | 0.0% | Total campus/district student enrollment (integer; source field `number_of_students`). |
| `economically_disadvantaged` | `DOUBLE` | 0.0% | Share of economically disadvantaged students as a 0–1 proportion (e.g., `0.85` = 85%; source field `economically_disadvantaged`). |
| `eb_el_students` | `DOUBLE` | 0.0% | Share of Emergent Bilingual / English Learner students as a 0–1 proportion (source field `eb_el_students`). |
| `overall_rating` | `VARCHAR` | 0.0% | Source attribute `overall_rating` (VARCHAR; publisher has not released a separate field definition). |
| `overall_score` | `DOUBLE` | 7.1% | Source attribute `overall_score` (DOUBLE; publisher has not released a separate field definition). |
| `student_achievement_rating` | `VARCHAR` | 0.0% | Source attribute `student_achievement_rating` (VARCHAR; publisher has not released a separate field definition). |
| `student_achievement_score` | `DOUBLE` | 8.2% | Source attribute `student_achievement_score` (DOUBLE; publisher has not released a separate field definition). |
| `school_progress_rating` | `VARCHAR` | 0.0% | Source attribute `school_progress_rating` (VARCHAR; publisher has not released a separate field definition). |
| `school_progress_score` | `DOUBLE` | 8.2% | Source attribute `school_progress_score` (DOUBLE; publisher has not released a separate field definition). |
| `academic_growth_rating` | `VARCHAR` | 0.0% | Source attribute `academic_growth_rating` (VARCHAR; publisher has not released a separate field definition). |
| `academic_growth_score` | `DOUBLE` | 8.74% | Source attribute `academic_growth_score` (DOUBLE; publisher has not released a separate field definition). |
| `relative_performance_rating` | `VARCHAR` | 0.0% | Source attribute `relative_performance_rating` (VARCHAR; publisher has not released a separate field definition). |
| `relative_performance_score` | `DOUBLE` | 8.2% | Source attribute `relative_performance_score` (DOUBLE; publisher has not released a separate field definition). |
| `closing_the_gaps_rating` | `VARCHAR` | 0.0% | Source attribute `closing_the_gaps_rating` (VARCHAR; publisher has not released a separate field definition). |
| `closing_the_gaps_score` | `DOUBLE` | 8.74% | Source attribute `closing_the_gaps_score` (DOUBLE; publisher has not released a separate field definition). |
| `distinction_postsecondary` | `VARCHAR` | 9.84% | Source attribute `distinction_postsecondary` (VARCHAR; publisher has not released a separate field definition). |
| `campus_number` | `VARCHAR` | 5.46% | Source attribute `campus_number` (VARCHAR; publisher has not released a separate field definition). |
| `campus` | `VARCHAR` | 5.46% | Source attribute `campus` (VARCHAR; publisher has not released a separate field definition). |
| `grades_served` | `VARCHAR` | 5.46% | Source attribute `grades_served` (VARCHAR; publisher has not released a separate field definition). |
| `distinction_ela_reading` | `VARCHAR` | 15.3% | Source attribute `distinction_ela_reading` (VARCHAR; publisher has not released a separate field definition). |
| `distinction_mathematics` | `VARCHAR` | 15.85% | Source attribute `distinction_mathematics` (VARCHAR; publisher has not released a separate field definition). |
| `distinction_science` | `VARCHAR` | 17.49% | Source attribute `distinction_science` (VARCHAR; publisher has not released a separate field definition). |
| `distinction_soc_studies` | `VARCHAR` | 63.39% | Source attribute `distinction_soc_studies` (VARCHAR; publisher has not released a separate field definition). |
| `distinction_progress` | `VARCHAR` | 15.3% | Source attribute `distinction_progress` (VARCHAR; publisher has not released a separate field definition). |
| `distinction_closing_the_gaps` | `VARCHAR` | 15.85% | Source attribute `distinction_closing_the_gaps` (VARCHAR; publisher has not released a separate field definition). |
| `us_congress_district` | `VARCHAR` | 5.46% | Source attribute `us_congress_district` (VARCHAR; publisher has not released a separate field definition). |
| `us_congress_election_district` | `VARCHAR` | 9.29% | Source attribute `us_congress_election_district` (VARCHAR; publisher has not released a separate field definition). |
| `tx_house_district` | `VARCHAR` | 5.46% | Source attribute `tx_house_district` (VARCHAR; publisher has not released a separate field definition). |
| `tx_house_election_district` | `VARCHAR` | 9.29% | Source attribute `tx_house_election_district` (VARCHAR; publisher has not released a separate field definition). |
| `tx_senate_district` | `VARCHAR` | 5.46% | Source attribute `tx_senate_district` (VARCHAR; publisher has not released a separate field definition). |
| `tx_senate_election_district` | `VARCHAR` | 9.29% | Source attribute `tx_senate_election_district` (VARCHAR; publisher has not released a separate field definition). |
| `campus_enrollment_type` | `VARCHAR` | 5.46% | Source attribute `campus_enrollment_type` (VARCHAR; publisher has not released a separate field definition). |
| `support_label` | `VARCHAR` | 90.71% | Source attribute `support_label` (VARCHAR; publisher has not released a separate field definition). |
| `paired_type` | `VARCHAR` | 98.91% | Source attribute `paired_type` (VARCHAR; publisher has not released a separate field definition). |
| `paired_campus_number` | `VARCHAR` | 98.91% | Source attribute `paired_campus_number` (VARCHAR; publisher has not released a separate field definition). |
| `paired_campus` | `VARCHAR` | 98.91% | Source attribute `paired_campus` (VARCHAR; publisher has not released a separate field definition). |
| `paired_campus_grades_served` | `VARCHAR` | 98.91% | Source attribute `paired_campus_grades_served` (VARCHAR; publisher has not released a separate field definition). |

## Known Upstream Notes

- Includes both all Cameron County ISD records (`district_number` prefix `031`, 10 districts + 144 campuses) AND all 29 Cameron-located campuses operated by charter networks or districts headquartered outside Cameron County (`charter = 'Yes'`: 28 campuses + Driscoll ISD's San Benito pre-K center `178905103`).
- `county` reflects the LEA headquarters county in TEA's statewide workbook (`nui6-x374`), not necessarily the physical campus county.
- South Texas ISD (`031916`) is a tri-county regional magnet district; its 5 campuses physically located in Hidalgo County (`031916001/004/005/009/041` in Edinburg/Mercedes) appear in this accountability table under `031916` but not in the spatially clipped Cameron County `tea-cameron-schools` layer.
- `economically_disadvantaged` and `eb_el_students` are cast to `DOUBLE` 0–1 proportions (multiply by 100 for percentages); TEA `.` placeholders for unrated/paired/small campuses are mapped to SQL `NULL`.

## License & Provenance

- **Producer:** Texas Education Agency (TEA)
- **Upstream source:** [https://data.texas.gov/dataset/Statewide-Accountability-Ratings-2025/nui6-x374](https://data.texas.gov/dataset/Statewide-Accountability-Ratings-2025/nui6-x374)
- **License:** `other` ([Terms of Use](https://tea.texas.gov/))
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
