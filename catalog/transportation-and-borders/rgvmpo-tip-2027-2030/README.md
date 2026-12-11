# RGVMPO Transportation Improvement Program (FY 2027–2030 TIP)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-tip-2027-2030/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

47 regional FY2027-2030 TIP highway/transit/bike-ped projects (22 in Cameron County), updated Aug 2026.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-tip-2027-2030/rgvmpo-tip-2027-2030.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `CSJ` | `VARCHAR` | 0.0% | Source attribute `CSJ` (VARCHAR; publisher has not released a separate field definition). |
| `Year` | `VARCHAR` | 0.0% | Source attribute `Year` (VARCHAR; publisher has not released a separate field definition). |
| `Project_Ph` | `VARCHAR` | 0.0% | Source attribute `Project_Ph` (VARCHAR; publisher has not released a separate field definition). |
| `Highway` | `VARCHAR` | 0.0% | Source attribute `Highway` (VARCHAR; publisher has not released a separate field definition). |
| `From_` | `VARCHAR` | 0.0% | Source attribute `From_` (VARCHAR; publisher has not released a separate field definition). |
| `To_` | `VARCHAR` | 0.0% | To (source field `To_`). |
| `Prjct_Desc` | `VARCHAR` | 0.0% | Source attribute `Prjct_Desc` (VARCHAR; publisher has not released a separate field definition). |
| `Prjct_spns` | `VARCHAR` | 0.0% | Source attribute `Prjct_spns` (VARCHAR; publisher has not released a separate field definition). |
| `Cat_1` | `BIGINT` | 0.0% | Source attribute `Cat_1` (BIGINT; publisher has not released a separate field definition). |
| `Cat_2` | `DOUBLE` | 0.0% | Source attribute `Cat_2` (DOUBLE; publisher has not released a separate field definition). |
| `Cat_3` | `VARCHAR` | 30.43% | Source attribute `Cat_3` (VARCHAR; publisher has not released a separate field definition). |
| `Cat__4__5_` | `VARCHAR` | 26.09% | Source attribute `Cat__4__5_` (VARCHAR; publisher has not released a separate field definition). |
| `Cat_7` | `VARCHAR` | 26.09% | Source attribute `Cat_7` (VARCHAR; publisher has not released a separate field definition). |
| `Cat_8` | `VARCHAR` | 26.09% | Source attribute `Cat_8` (VARCHAR; publisher has not released a separate field definition). |
| `Cat_9` | `BIGINT` | 0.0% | Source attribute `Cat_9` (BIGINT; publisher has not released a separate field definition). |
| `CAT_10_CBI` | `DOUBLE` | 0.0% | Source attribute `CAT_10_CBI` (DOUBLE; publisher has not released a separate field definition). |
| `CAT_10_Ear` | `DOUBLE` | 0.0% | Source attribute `CAT_10_Ear` (DOUBLE; publisher has not released a separate field definition). |
| `Cat_11` | `DOUBLE` | 0.0% | Source attribute `Cat_11` (DOUBLE; publisher has not released a separate field definition). |
| `Rider_11` | `BIGINT` | 0.0% | Source attribute `Rider_11` (BIGINT; publisher has not released a separate field definition). |
| `Cat_12` | `BIGINT` | 0.0% | Source attribute `Cat_12` (BIGINT; publisher has not released a separate field definition). |
| `Other_Loca` | `DOUBLE` | 0.0% | Source attribute `Other_Loca` (DOUBLE; publisher has not released a separate field definition). |
| `TRENDS` | `INTEGER` | 100.0% | Source attribute `TRENDS` (VARCHAR; publisher has not released a separate field definition). |
| `Notes` | `VARCHAR` | 73.91% | Source attribute `Notes` (VARCHAR; publisher has not released a separate field definition). |
| `Status` | `VARCHAR` | 30.43% | Source attribute `Status` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Rio Grande Valley Metropolitan Planning Organization
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/FY27_30_AUG_2026/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/FY27_30_AUG_2026/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `23`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
