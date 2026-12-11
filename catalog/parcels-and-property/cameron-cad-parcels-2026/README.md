# Cameron County Appraisal District (CCAD) Parcels (Sept 2026)

**[Open in data browser](https://956maps.com/#/parcels-and-property/cameron-cad-parcels-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Complete countywide 188,017 parcel polygon layer (Sept 2026 release) covering all 19 cities + unincorporated Cameron County with situs address, market/appraised/assessed values, year built, living area, land/imp breakdown, legal description, and taxing entities.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-cad-parcels-2026/cameron-cad-parcels-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `fid` | `BIGINT` | 0.0% | Source attribute `fid` (BIGINT; publisher has not released a separate field definition). |
| `multown` | `VARCHAR` | 1.57% | multOwn (source field `multown`). |
| `lndhs` | `BIGINT` | 0.0% | lndHS (source field `lndhs`). |
| `pid` | `BIGINT` | 0.0% | pID (source field `pid`). |
| `subcode` | `VARCHAR` | 1.57% | subCode (source field `subcode`). |
| `situsno` | `VARCHAR` | 27.63% | situsNo (source field `situsno`). |
| `shape_star` | `DOUBLE` | 0.0% | Shape_STAr (source field `shape_star`). |
| `legal1` | `VARCHAR` | 1.57% | Source attribute `legal1` (VARCHAR; publisher has not released a separate field definition). |
| `deeddt` | `VARCHAR` | 5.82% | deedDt (source field `deeddt`). |
| `created_da` | `TIMESTAMP WITH TIME ZONE` | 88.15% | Source attribute `created_da` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `sch` | `VARCHAR` | 1.02% | Source attribute `sch` (VARCHAR; publisher has not released a separate field definition). |
| `sqft` | `DOUBLE` | 0.0% | sqFt (source field `sqft`). |
| `caploss` | `BIGINT` | 0.0% | capLoss (source field `caploss`). |
| `block` | `VARCHAR` | 6.76% | Source attribute `block` (VARCHAR; publisher has not released a separate field definition). |
| `sitpfx` | `VARCHAR` | 83.64% | sitPfx (source field `sitpfx`). |
| `lndnhs` | `BIGINT` | 0.0% | lndNHS (source field `lndnhs`). |
| `docnum` | `VARCHAR` | 27.91% | docNum (source field `docnum`). |
| `aguse` | `BIGINT` | 0.0% | agUse (source field `aguse`). |
| `sitstr` | `VARCHAR` | 5.14% | sitStr (source field `sitstr`). |
| `imphs` | `BIGINT` | 0.0% | impHS (source field `imphs`). |
| `agloss` | `BIGINT` | 0.0% | agLoss (source field `agloss`). |
| `volume` | `VARCHAR` | 54.9% | Source attribute `volume` (VARCHAR; publisher has not released a separate field definition). |
| `market` | `BIGINT` | 0.0% | Source attribute `market` (BIGINT; publisher has not released a separate field definition). |
| `exms` | `VARCHAR` | 57.98% | Source attribute `exms` (VARCHAR; publisher has not released a separate field definition). |
| `agmkt` | `BIGINT` | 0.0% | agMkt (source field `agmkt`). |
| `sitzip` | `VARCHAR` | 68.64% | sitZip (source field `sitzip`). |
| `acres` | `DOUBLE` | 0.0% | Source attribute `acres` (DOUBLE; publisher has not released a separate field definition). |
| `page` | `VARCHAR` | 54.77% | Source attribute `page` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE__Length` | `DOUBLE` | 0.0% | Source attribute `SHAPE__Length` (DOUBLE; publisher has not released a separate field definition). |
| `deedrecdt` | `VARCHAR` | 7.36% | deedRecDt (source field `deedrecdt`). |
| `assessed` | `BIGINT` | 0.0% | Source attribute `assessed` (BIGINT; publisher has not released a separate field definition). |
| `tract` | `VARCHAR` | 99.98% | Source attribute `tract` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 30.77% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `deedtype` | `VARCHAR` | 5.51% | deedType (source field `deedtype`). |
| `proptype` | `VARCHAR` | 1.02% | propType (source field `proptype`). |
| `impnhs` | `BIGINT` | 0.0% | impNHS (source field `impnhs`). |
| `last_edi_1` | `TIMESTAMP WITH TIME ZONE` | 70.54% | Source attribute `last_edi_1` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `situsdispl` | `VARCHAR` | 1.57% | situsDispl (source field `situsdispl`). |
| `geo_id` | `VARCHAR` | 0.77% | GEO_ID (source field `geo_id`). |
| `pyear` | `BIGINT` | 0.0% | pYear (source field `pyear`). |
| `lot` | `VARCHAR` | 3.08% | Source attribute `lot` (VARCHAR; publisher has not released a separate field definition). |
| `shape_stle` | `DOUBLE` | 0.0% | Shape_STLe (source field `shape_stle`). |
| `statecd` | `VARCHAR` | 1.57% | stateCd (source field `statecd`). |
| `sitsfx` | `VARCHAR` | 30.9% | sitSfx (source field `sitsfx`). |
| `class` | `VARCHAR` | 31.71% | Source attribute `class` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE__Area` | `DOUBLE` | 0.0% | Source attribute `SHAPE__Area` (DOUBLE; publisher has not released a separate field definition). |
| `parcelsdt` | `VARCHAR` | 0.23% | parcelsDt (source field `parcelsdt`). |
| `sitcity` | `VARCHAR` | 23.88% | sitCity (source field `sitcity`). |
| `prop_id` | `BIGINT` | 0.0% | PROP_ID (source field `prop_id`). |
| `appraised` | `BIGINT` | 0.0% | Source attribute `appraised` (BIGINT; publisher has not released a separate field definition). |
| `objectid_1` | `BIGINT` | 0.0% | OBJECTID_1 (source field `objectid_1`). |
| `prollcorr` | `BIGINT` | 0.0% | pRollCorr (source field `prollcorr`). |
| `yrbuilt` | `BIGINT` | 32.5% | yrBuilt (source field `yrbuilt`). |
| `entities` | `VARCHAR` | 1.57% | Source attribute `entities` (VARCHAR; publisher has not released a separate field definition). |
| `subdesc` | `VARCHAR` | 1.58% | subDesc (source field `subdesc`). |
| `geoid` | `VARCHAR` | 1.02% | geoID (source field `geoid`). |
| `exportdt` | `VARCHAR` | 0.23% | exportDt (source field `exportdt`). |
| `lvgarea` | `DOUBLE` | 0.0% | lvgArea (source field `lvgarea`). |
| `objectid` | `BIGINT` | 0.0% | OBJECTID (source field `objectid`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- `prop_id` and `geo_id` are **not** unique primary keys upstream: 188,017 rows span 178,258 distinct `prop_id` values. Placeholder/non-parcel polygons (`prop_id IN (0, 100, 300, 301, 302)`) account for 1,425 rows with blank `geo_id` and `acres = 0`, and 3,413 real `prop_id` values span multiple polygons.
- Redundant upstream identifier twins disagree on a subset of rows (`prop_id != pid` on 430 rows; `geo_id != geoid` on 1,287 rows).
- Date/numeric sentinels were cleaned (`deedrecdt = '0000-00-00'`, `deeddt = '1900-01-01'`, `yrbuilt IN (0, 9999)`, and malformed `sitzip` codes mapped to `NULL`; whitespace-only cells converted to `NULL`; internal staff columns `created_us`/`last_edite` dropped). Note that upstream `deeddt = '2000-01-01'` (15,918 rows) is a common default placeholder, `sqft` is capped at `100,000,000.0` on large tracts (use `acres * 43560`), `pyear = 2027` appears on most rows in the Sept-2026 release, and `sitcity` contains mixed case and misspellings (`Brownsville`, `BROWNSVILL`, `BROWNVILLE`).
- Two upstream records had null/invalid geometries and were omitted (`188,017` valid parcels retained from `188,019` upstream records). Upstream `SHAPE__Area` reflects Web Mercator m² (+24.2% distortion at 26° N) while `shape_star` is State Plane ft²; use geodesic calculations or `acres` for true area.

## License & Provenance

- **Producer:** Cameron Appraisal District / City of Brownsville Enterprise GIS
- **Upstream source:** [https://cobgis.brownsvilletx.gov/arcgis/rest/services/Hosted/CameronCAD_Parcels_Sep2026/FeatureServer/0](https://cobgis.brownsvilletx.gov/arcgis/rest/services/Hosted/CameronCAD_Parcels_Sep2026/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `188,017`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
