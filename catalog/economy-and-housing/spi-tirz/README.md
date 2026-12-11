# South Padre Island Tax Increment Reinvestment Zone (TIRZ) Parcels

**[Open in data browser](https://956maps.com/#/economy-and-housing/spi-tirz/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

277 SPI TIRZ parcels with 2011-2024 market value growth fields.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/spi-tirz/spi-tirz.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID_12` | `BIGINT` | 0.0% | Source attribute `OBJECTID_12` (BIGINT; publisher has not released a separate field definition). |
| `Join_Count` | `BIGINT` | 0.0% | Source attribute `Join_Count` (BIGINT; publisher has not released a separate field definition). |
| `TARGET_FID` | `BIGINT` | 0.0% | Source attribute `TARGET_FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `GEO_ID` | `VARCHAR` | 0.0% | Source attribute `GEO_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PROP_ID` | `BIGINT` | 0.0% | Source attribute `PROP_ID` (BIGINT; publisher has not released a separate field definition). |
| `created_us` | `VARCHAR` | 88.81% | Source attribute `created_us` (VARCHAR; publisher has not released a separate field definition). |
| `created_da` | `TIMESTAMP WITH TIME ZONE` | 88.81% | Source attribute `created_da` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `last_edite` | `VARCHAR` | 65.34% | Source attribute `last_edite` (VARCHAR; publisher has not released a separate field definition). |
| `last_edi_1` | `TIMESTAMP WITH TIME ZONE` | 65.34% | Source attribute `last_edi_1` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `pYear` | `BIGINT` | 0.0% | Source attribute `pYear` (BIGINT; publisher has not released a separate field definition). |
| `pRollCorr` | `BIGINT` | 0.0% | Source attribute `pRollCorr` (BIGINT; publisher has not released a separate field definition). |
| `propType` | `VARCHAR` | 0.0% | Source attribute `propType` (VARCHAR; publisher has not released a separate field definition). |
| `sch` | `VARCHAR` | 0.0% | Source attribute `sch` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `stateCd` | `VARCHAR` | 0.0% | Source attribute `stateCd` (VARCHAR; publisher has not released a separate field definition). |
| `pID` | `BIGINT` | 0.0% | Source attribute `pID` (BIGINT; publisher has not released a separate field definition). |
| `geoID` | `VARCHAR` | 0.0% | Source attribute `geoID` (VARCHAR; publisher has not released a separate field definition). |
| `multOwn` | `VARCHAR` | 0.0% | Source attribute `multOwn` (VARCHAR; publisher has not released a separate field definition). |
| `situsNo` | `VARCHAR` | 54.51% | Source attribute `situsNo` (VARCHAR; publisher has not released a separate field definition). |
| `sitPfx` | `VARCHAR` | 68.59% | Source attribute `sitPfx` (VARCHAR; publisher has not released a separate field definition). |
| `sitStr` | `VARCHAR` | 1.81% | Source attribute `sitStr` (VARCHAR; publisher has not released a separate field definition). |
| `sitSfx` | `VARCHAR` | 12.64% | Source attribute `sitSfx` (VARCHAR; publisher has not released a separate field definition). |
| `sitCity` | `VARCHAR` | 25.63% | Source attribute `sitCity` (VARCHAR; publisher has not released a separate field definition). |
| `sitZip` | `VARCHAR` | 27.44% | Source attribute `sitZip` (VARCHAR; publisher has not released a separate field definition). |
| `situsDispl` | `VARCHAR` | 0.0% | Source attribute `situsDispl` (VARCHAR; publisher has not released a separate field definition). |
| `exms` | `VARCHAR` | 97.83% | Source attribute `exms` (VARCHAR; publisher has not released a separate field definition). |
| `entities` | `VARCHAR` | 0.0% | Source attribute `entities` (VARCHAR; publisher has not released a separate field definition). |
| `subDesc` | `VARCHAR` | 0.0% | Source attribute `subDesc` (VARCHAR; publisher has not released a separate field definition). |
| `subCode` | `VARCHAR` | 0.0% | Source attribute `subCode` (VARCHAR; publisher has not released a separate field definition). |
| `lot` | `VARCHAR` | 0.0% | Source attribute `lot` (VARCHAR; publisher has not released a separate field definition). |
| `block` | `VARCHAR` | 7.58% | Source attribute `block` (VARCHAR; publisher has not released a separate field definition). |
| `lvgArea` | `DOUBLE` | 0.0% | Source attribute `lvgArea` (DOUBLE; publisher has not released a separate field definition). |
| `acres` | `DOUBLE` | 0.0% | Source attribute `acres` (DOUBLE; publisher has not released a separate field definition). |
| `sqFt` | `DOUBLE` | 0.0% | Source attribute `sqFt` (DOUBLE; publisher has not released a separate field definition). |
| `legal1` | `VARCHAR` | 0.0% | Source attribute `legal1` (VARCHAR; publisher has not released a separate field definition). |
| `class` | `VARCHAR` | 63.18% | Source attribute `class` (VARCHAR; publisher has not released a separate field definition). |
| `yrBuilt` | `BIGINT` | 0.0% | Source attribute `yrBuilt` (BIGINT; publisher has not released a separate field definition). |
| `deedRecDt` | `VARCHAR` | 6.86% | Source attribute `deedRecDt` (VARCHAR; publisher has not released a separate field definition). |
| `deedDt` | `VARCHAR` | 6.86% | Source attribute `deedDt` (VARCHAR; publisher has not released a separate field definition). |
| `deedType` | `VARCHAR` | 6.86% | Source attribute `deedType` (VARCHAR; publisher has not released a separate field definition). |
| `volume` | `VARCHAR` | 56.68% | Source attribute `volume` (VARCHAR; publisher has not released a separate field definition). |
| `page` | `VARCHAR` | 56.68% | Source attribute `page` (VARCHAR; publisher has not released a separate field definition). |
| `docNum` | `VARCHAR` | 26.71% | Source attribute `docNum` (VARCHAR; publisher has not released a separate field definition). |
| `lndHS` | `BIGINT` | 0.0% | Source attribute `lndHS` (BIGINT; publisher has not released a separate field definition). |
| `lndNHS` | `BIGINT` | 0.0% | Source attribute `lndNHS` (BIGINT; publisher has not released a separate field definition). |
| `agMkt` | `BIGINT` | 0.0% | Source attribute `agMkt` (BIGINT; publisher has not released a separate field definition). |
| `impHS` | `BIGINT` | 0.0% | Source attribute `impHS` (BIGINT; publisher has not released a separate field definition). |
| `impNHS` | `BIGINT` | 0.0% | Source attribute `impNHS` (BIGINT; publisher has not released a separate field definition). |
| `market` | `BIGINT` | 0.0% | Source attribute `market` (BIGINT; publisher has not released a separate field definition). |
| `agUse` | `BIGINT` | 0.0% | Source attribute `agUse` (BIGINT; publisher has not released a separate field definition). |
| `agLoss` | `BIGINT` | 0.0% | Source attribute `agLoss` (BIGINT; publisher has not released a separate field definition). |
| `appraised` | `BIGINT` | 0.0% | Source attribute `appraised` (BIGINT; publisher has not released a separate field definition). |
| `capLoss` | `BIGINT` | 0.0% | Source attribute `capLoss` (BIGINT; publisher has not released a separate field definition). |
| `assessed` | `BIGINT` | 0.0% | Source attribute `assessed` (BIGINT; publisher has not released a separate field definition). |
| `parcelsDt` | `VARCHAR` | 0.0% | Source attribute `parcelsDt` (VARCHAR; publisher has not released a separate field definition). |
| `exportDt` | `VARCHAR` | 0.0% | Source attribute `exportDt` (VARCHAR; publisher has not released a separate field definition). |
| `YEAR_TIRZ` | `VARCHAR` | 0.0% | Source attribute `YEAR_TIRZ` (VARCHAR; publisher has not released a separate field definition). |
| `NUM` | `DOUBLE` | 16.97% | Source attribute `NUM` (DOUBLE; publisher has not released a separate field definition). |
| `COMMENTS` | `VARCHAR` | 81.59% | Source attribute `COMMENTS` (VARCHAR; publisher has not released a separate field definition). |
| `PID_NOTES` | `VARCHAR` | 88.45% | Source attribute `PID_NOTES` (VARCHAR; publisher has not released a separate field definition). |
| `Property_ID` | `DOUBLE` | 16.97% | Property ID (source field `Property_ID`). |
| `YEAR_ORD` | `BIGINT` | 0.0% | YEAR ORD (source field `YEAR_ORD`). |
| `F2011` | `DOUBLE` | 63.9% | 2011 (source field `F2011`). |
| `F2014` | `DOUBLE` | 17.33% | 2014 (source field `F2014`). |
| `F2015` | `DOUBLE` | 63.9% | 2015 (source field `F2015`). |
| `F2024` | `DOUBLE` | 17.69% | 2024 (source field `F2024`). |
| `Market_Value_2024` | `DOUBLE` | 16.97% | Market Value 2024 (source field `Market_Value_2024`). |
| `Difference_2014_Market_2024` | `DOUBLE` | 16.97% | Difference 2014_Market_2024 (source field `Difference_2014_Market_2024`). |
| `School_Code` | `VARCHAR` | 16.97% | School Code (source field `School_Code`). |
| `Map_ID` | `VARCHAR` | 16.97% | Map ID (source field `Map_ID`). |
| `Market_Area` | `VARCHAR` | 17.69% | Market Area (source field `Market_Area`). |
| `Street_Primary` | `VARCHAR` | 18.77% | Street Primary (source field `Street_Primary`). |
| `Legal_Description` | `VARCHAR` | 16.97% | Legal Description (source field `Legal_Description`). |
| `Market_Value` | `DOUBLE` | 16.97% | Market Value (source field `Market_Value`). |
| `Year` | `DOUBLE` | 16.97% | Source attribute `Year` (DOUBLE; publisher has not released a separate field definition). |
| `Subset` | `VARCHAR` | 16.97% | Source attribute `Subset` (VARCHAR; publisher has not released a separate field definition). |
| `Improvement_Classes` | `VARCHAR` | 72.2% | Improvement Classes (source field `Improvement_Classes`). |
| `Notice_Value` | `DOUBLE` | 16.97% | Notice Value (source field `Notice_Value`). |
| `State_Codes` | `VARCHAR` | 16.97% | State Codes (source field `State_Codes`). |
| `Appraised_Value` | `DOUBLE` | 16.97% | Appraised Value (source field `Appraised_Value`). |
| `Taxing_Units` | `VARCHAR` | 16.97% | Taxing Units (source field `Taxing_Units`). |
| `Property_Type` | `VARCHAR` | 16.97% | Property Type (source field `Property_Type`). |
| `Situs_Address` | `VARCHAR` | 18.77% | Situs Address (source field `Situs_Address`). |
| `AS_Code` | `DOUBLE` | 16.97% | AS Code (source field `AS_Code`). |
| `Active` | `VARCHAR` | 16.97% | Source attribute `Active` (VARCHAR; publisher has not released a separate field definition). |
| `Abstract_Subdivision_Name` | `VARCHAR` | 16.97% | Abstract Subdivision Name (source field `Abstract_Subdivision_Name`). |
| `Land_Acres` | `DOUBLE` | 16.97% | Land Acres (source field `Land_Acres`). |
| `Improvement_Type` | `VARCHAR` | 58.48% | Improvement Type (source field `Improvement_Type`). |
| `Property_Tags` | `VARCHAR` | 91.34% | Property Tags (source field `Property_Tags`). |
| `Inspection_Complete` | `VARCHAR` | 16.97% | Inspection Complete (source field `Inspection_Complete`). |
| `Improvement_Only` | `VARCHAR` | 16.97% | Improvement Only (source field `Improvement_Only`). |
| `Land_Only` | `VARCHAR` | 16.97% | Land Only (source field `Land_Only`). |
| `Appraiser` | `VARCHAR` | 19.86% | Source attribute `Appraiser` (VARCHAR; publisher has not released a separate field definition). |
| `Land_Model` | `VARCHAR` | 17.69% | Land Model (source field `Land_Model`). |
| `Zip` | `VARCHAR` | 43.68% | 5-digit USPS ZIP code normalized from float (`78597.0` -> `'78597'`). |
| `Imp_Condition` | `VARCHAR` | 78.34% | Imp Condition (source field `Imp_Condition`). |
| `Land_Sqft` | `DOUBLE` | 16.97% | Land Sqft (source field `Land_Sqft`). |
| `Net_Appraised_Value` | `DOUBLE` | 16.97% | Net Appraised Value (source field `Net_Appraised_Value`). |
| `Valuation_Type` | `VARCHAR` | 17.69% | Valuation Type (source field `Valuation_Type`). |
| `Valuation_Source` | `VARCHAR` | 92.78% | Valuation Source (source field `Valuation_Source`). |
| `Special_Use_Reset_Flag` | `VARCHAR` | 16.97% | Special Use Reset Flag (source field `Special_Use_Reset_Flag`). |
| `Land_Value` | `DOUBLE` | 16.97% | Land Value (source field `Land_Value`). |
| `Improvement_Value` | `DOUBLE` | 16.97% | Improvement Value (source field `Improvement_Value`). |
| `Difference_2014_Market_2024_` | `DOUBLE` | 16.97% | Source attribute `Difference_2014_Market_2024_` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `Label` | `VARCHAR` | 0.0% | Source attribute `Label` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Normalized `Zip` from `DOUBLE` to 5-char `VARCHAR`, converted 2145 whitespace-only cells (including `sitZip` and `tract`) to SQL `NULL`, and dropped 8 100%-null upstream join columns.

## License & Provenance

- **Producer:** Cameron County CCDOT / City of South Padre Island
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/SPI_TIRZ_MASTER_WFL1/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/SPI_TIRZ_MASTER_WFL1/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `277`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
