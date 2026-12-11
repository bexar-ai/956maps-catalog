# City of La Feria Official Zoning Districts

**[Open in data browser](https://956maps.com/#/parcels-and-property/la-feria-zoning/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

6,880 parcel-level zoning district polygons (ZONE, DISTRICT) updated Jan 2026. Joined to CCAD attributes —

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/la-feria-zoning/la-feria-zoning.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ZONE` | `VARCHAR` | 42.54% | Source attribute `ZONE` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 0.12% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID_1` | `DOUBLE` | 0.12% | Source attribute `OBJECTID_1` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID_1_1` | `DOUBLE` | 0.12% | OBJECTID (source field `OBJECTID_1_1`). |
| `GEO_ID` | `VARCHAR` | 1.28% | Source attribute `GEO_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PROP_ID` | `BIGINT` | 0.12% | Source attribute `PROP_ID` (DOUBLE; publisher has not released a separate field definition). |
| `created_da` | `TIMESTAMP WITH TIME ZONE` | 85.77% | Source attribute `created_da` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `last_edi_1` | `TIMESTAMP WITH TIME ZONE` | 64.4% | Source attribute `last_edi_1` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Shape_STAr` | `DOUBLE` | 0.12% | Source attribute `Shape_STAr` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_STLe` | `DOUBLE` | 0.12% | Source attribute `Shape_STLe` (DOUBLE; publisher has not released a separate field definition). |
| `pYear` | `DOUBLE` | 0.12% | Source attribute `pYear` (DOUBLE; publisher has not released a separate field definition). |
| `pRollCorr` | `DOUBLE` | 0.12% | Source attribute `pRollCorr` (DOUBLE; publisher has not released a separate field definition). |
| `propType` | `VARCHAR` | 1.41% | Source attribute `propType` (VARCHAR; publisher has not released a separate field definition). |
| `sch` | `VARCHAR` | 1.41% | Source attribute `sch` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 43.52% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `stateCd` | `VARCHAR` | 2.02% | Source attribute `stateCd` (VARCHAR; publisher has not released a separate field definition). |
| `pID` | `BIGINT` | 0.12% | Source attribute `pID` (DOUBLE; publisher has not released a separate field definition). |
| `geoID` | `VARCHAR` | 1.41% | Source attribute `geoID` (VARCHAR; publisher has not released a separate field definition). |
| `multOwn` | `VARCHAR` | 2.02% | Source attribute `multOwn` (VARCHAR; publisher has not released a separate field definition). |
| `situsNo` | `VARCHAR` | 33.6% | Source attribute `situsNo` (VARCHAR; publisher has not released a separate field definition). |
| `sitPfx` | `VARCHAR` | 76.24% | Source attribute `sitPfx` (VARCHAR; publisher has not released a separate field definition). |
| `sitStr` | `VARCHAR` | 4.36% | Source attribute `sitStr` (VARCHAR; publisher has not released a separate field definition). |
| `sitSfx` | `VARCHAR` | 35.29% | Source attribute `sitSfx` (VARCHAR; publisher has not released a separate field definition). |
| `sitCity` | `VARCHAR` | 26.95% | Source attribute `sitCity` (VARCHAR; publisher has not released a separate field definition). |
| `sitZip` | `VARCHAR` | 45.8% | Source attribute `sitZip` (VARCHAR; publisher has not released a separate field definition). |
| `situsDispl` | `VARCHAR` | 2.02% | Source attribute `situsDispl` (VARCHAR; publisher has not released a separate field definition). |
| `exms` | `VARCHAR` | 60.81% | Source attribute `exms` (VARCHAR; publisher has not released a separate field definition). |
| `entities` | `VARCHAR` | 2.02% | Source attribute `entities` (VARCHAR; publisher has not released a separate field definition). |
| `subDesc` | `VARCHAR` | 2.02% | Source attribute `subDesc` (VARCHAR; publisher has not released a separate field definition). |
| `subCode` | `VARCHAR` | 2.02% | Source attribute `subCode` (VARCHAR; publisher has not released a separate field definition). |
| `lot` | `VARCHAR` | 6.13% | Source attribute `lot` (VARCHAR; publisher has not released a separate field definition). |
| `tract` | `INTEGER` | 100.0% | Source attribute `tract` (VARCHAR; publisher has not released a separate field definition). |
| `block` | `VARCHAR` | 15.81% | Source attribute `block` (VARCHAR; publisher has not released a separate field definition). |
| `lvgArea` | `DOUBLE` | 0.12% | Source attribute `lvgArea` (DOUBLE; publisher has not released a separate field definition). |
| `acres` | `DOUBLE` | 0.12% | Source attribute `acres` (DOUBLE; publisher has not released a separate field definition). |
| `sqFt` | `DOUBLE` | 0.12% | Source attribute `sqFt` (DOUBLE; publisher has not released a separate field definition). |
| `legal1` | `VARCHAR` | 2.02% | Source attribute `legal1` (VARCHAR; publisher has not released a separate field definition). |
| `class` | `VARCHAR` | 37.5% | Source attribute `class` (VARCHAR; publisher has not released a separate field definition). |
| `yrBuilt` | `DOUBLE` | 0.12% | Source attribute `yrBuilt` (DOUBLE; publisher has not released a separate field definition). |
| `deedRecDt` | `VARCHAR` | 7.66% | Source attribute `deedRecDt` (VARCHAR; publisher has not released a separate field definition). |
| `deedDt` | `VARCHAR` | 5.94% | Source attribute `deedDt` (VARCHAR; publisher has not released a separate field definition). |
| `deedType` | `VARCHAR` | 6.1% | Source attribute `deedType` (VARCHAR; publisher has not released a separate field definition). |
| `volume` | `VARCHAR` | 55.77% | Source attribute `volume` (VARCHAR; publisher has not released a separate field definition). |
| `page` | `VARCHAR` | 55.65% | Source attribute `page` (VARCHAR; publisher has not released a separate field definition). |
| `docNum` | `VARCHAR` | 29.65% | Source attribute `docNum` (VARCHAR; publisher has not released a separate field definition). |
| `lndHS` | `DOUBLE` | 0.12% | Source attribute `lndHS` (DOUBLE; publisher has not released a separate field definition). |
| `lndNHS` | `DOUBLE` | 0.12% | Source attribute `lndNHS` (DOUBLE; publisher has not released a separate field definition). |
| `agMkt` | `DOUBLE` | 0.12% | Source attribute `agMkt` (DOUBLE; publisher has not released a separate field definition). |
| `impHS` | `DOUBLE` | 0.12% | Source attribute `impHS` (DOUBLE; publisher has not released a separate field definition). |
| `impNHS` | `DOUBLE` | 0.12% | Source attribute `impNHS` (DOUBLE; publisher has not released a separate field definition). |
| `market` | `DOUBLE` | 0.12% | Source attribute `market` (DOUBLE; publisher has not released a separate field definition). |
| `agUse` | `DOUBLE` | 0.12% | Source attribute `agUse` (DOUBLE; publisher has not released a separate field definition). |
| `agLoss` | `DOUBLE` | 0.12% | Source attribute `agLoss` (DOUBLE; publisher has not released a separate field definition). |
| `appraised` | `DOUBLE` | 0.12% | Source attribute `appraised` (DOUBLE; publisher has not released a separate field definition). |
| `capLoss` | `DOUBLE` | 0.12% | Source attribute `capLoss` (DOUBLE; publisher has not released a separate field definition). |
| `assessed` | `DOUBLE` | 0.12% | Source attribute `assessed` (DOUBLE; publisher has not released a separate field definition). |
| `parcelsDt` | `VARCHAR` | 0.23% | Source attribute `parcelsDt` (VARCHAR; publisher has not released a separate field definition). |
| `exportDt` | `VARCHAR` | 0.23% | Source attribute `exportDt` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream layer is a September 2025 CAD parcel snapshot (`parcelsDt = '2025-09-05'`) carrying a `ZONE` attribute (`2,927 / 6,880` rows were `'N/A'`, now `NULL`) and constant `DISTRICT = 'NO ZONE'`. Join `PROP_ID` against `cameron-cad-parcels-2026` for current 2026 appraisal attributes.
- Internal staff columns (`created_us`/`last_edite`) were dropped, whitespace-only strings were converted to `NULL`, `PROP_ID`/`pID` were cast to integer, and malformed `sitZip` values were cleaned.

## License & Provenance

- **Producer:** City of La Feria GIS
- **Upstream source:** [https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_ZONING_DISTRICTS_VIEW/FeatureServer/0](https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_ZONING_DISTRICTS_VIEW/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `6,880`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
