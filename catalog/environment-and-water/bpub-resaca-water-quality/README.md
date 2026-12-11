# Brownsville PUB Resaca Water Quality Monitoring Samples

**[Open in data browser](https://956maps.com/#/environment-and-water/bpub-resaca-water-quality/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

250 resaca water quality monitoring samples with temperature, turbidity, DO, pH, TDS, chlorophyll, phosphorus, TKN, and E. coli.

## Upstream Data Warning: Shifted Column Headers

> **Critical Upstream Bug (BPUB Shapefile Header Truncation):** The upstream Brownsville PUB ArcGIS FeatureServer was published from a truncated 10-character shapefile schema where multiple water-quality columns are shifted relative to their headers. **Querying `E_Coli__MP` or `Secchi_Dep` directly will return the wrong physical quantity.**

| Column in Parquet | Misleading Header | Actual Measurement Held in Column | Typical Values |
| --- | --- | --- | --- |
| `Secchi_Dep` | Secchi Depth | **Specific Conductance (µS/cm)** | `2400–3821` |
| `Secchi_D_1` | *(truncated)* | **Actual Secchi Depth (cm)** | `32.5–52.5` |
| `E_Coli__MP` | E. coli (MPN) | **Nitrate / Ammonia (mg/L)** | `<0.290`, `0.179` |
| `E_Coli___1` | *(truncated)* | **Actual E. coli (MPN/100 mL, IDEXX Colilert)** | `1986.3`, `>2419.6` |
| `DO` / `DO_1` | DO | **`DO` = mg/L**, **`DO_1` = % saturation** | `5.06` / `56` |
| `TSS__mg_L_` / `VSS__mg_L_` / `VSS__mg_L1` | TSS / VSS | **`VSS__mg_L_` = actual TSS (mg/L)**; **`VSS__mg_L1` = actual VSS (mg/L)** | `23` / `12` |
| `Alkalinity` / `Alkalini_1` | Alkalinity | **`Alkalinity` = Total Hardness**; **`Alkalini_1` = actual Alkalinity** | `504` / `144.5` |
| `Date` / `Field5` / `Year` | Date | **`Date` = month name** (`March`), **`Field5` = day** (`22`), **`Year` = 2016–2018** | `March`, `22`, `2017` |

Original column names are preserved verbatim for upstream traceability; alias them explicitly in SQL queries (see [AGENTS.md](AGENTS.md)).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-water-quality/bpub-resaca-water-quality.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Location` | `VARCHAR` | 0.0% | Source attribute `Location` (VARCHAR; publisher has not released a separate field definition). |
| `Site_Name` | `VARCHAR` | 0.0% | Source attribute `Site_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Sample_ID` | `VARCHAR` | 0.0% | Source attribute `Sample_ID` (VARCHAR; publisher has not released a separate field definition). |
| `Date` | `VARCHAR` | 0.0% | Source attribute `Date` (VARCHAR; publisher has not released a separate field definition). |
| `Field5` | `BIGINT` | 0.0% | Source attribute `Field5` (BIGINT; publisher has not released a separate field definition). |
| `Year` | `BIGINT` | 0.0% | Source attribute `Year` (BIGINT; publisher has not released a separate field definition). |
| `Time` | `VARCHAR` | 0.0% | Source attribute `Time` (VARCHAR; publisher has not released a separate field definition). |
| `Temp__°C_` | `DOUBLE` | 0.0% | Source attribute `Temp__°C_` (DOUBLE; publisher has not released a separate field definition). |
| `Depth__m_` | `DOUBLE` | 0.0% | Source attribute `Depth__m_` (DOUBLE; publisher has not released a separate field definition). |
| `Secchi_Dep` | `VARCHAR` | 0.0% | Source attribute `Secchi_Dep` (VARCHAR; publisher has not released a separate field definition). |
| `Secchi_D_1` | `VARCHAR` | 0.0% | Source attribute `Secchi_D_1` (VARCHAR; publisher has not released a separate field definition). |
| `Turbidity` | `DOUBLE` | 0.0% | Source attribute `Turbidity` (DOUBLE; publisher has not released a separate field definition). |
| `DO` | `VARCHAR` | 0.0% | Source attribute `DO` (VARCHAR; publisher has not released a separate field definition). |
| `DO_1` | `VARCHAR` | 0.0% | Source attribute `DO_1` (VARCHAR; publisher has not released a separate field definition). |
| `pH` | `DOUBLE` | 0.0% | Source attribute `pH` (DOUBLE; publisher has not released a separate field definition). |
| `TDS` | `BIGINT` | 0.0% | Source attribute `TDS` (BIGINT; publisher has not released a separate field definition). |
| `Chlorophyl` | `DOUBLE` | 0.0% | Source attribute `Chlorophyl` (DOUBLE; publisher has not released a separate field definition). |
| `Carlson_s` | `BIGINT` | 0.0% | Source attribute `Carlson_s` (BIGINT; publisher has not released a separate field definition). |
| `TSS__mg_L_` | `VARCHAR` | 0.0% | Source attribute `TSS__mg_L_` (VARCHAR; publisher has not released a separate field definition). |
| `VSS__mg_L_` | `VARCHAR` | 0.0% | Source attribute `VSS__mg_L_` (VARCHAR; publisher has not released a separate field definition). |
| `VSS__mg_L1` | `VARCHAR` | 0.0% | Source attribute `VSS__mg_L1` (VARCHAR; publisher has not released a separate field definition). |
| `Alkalinity` | `VARCHAR` | 0.0% | Source attribute `Alkalinity` (VARCHAR; publisher has not released a separate field definition). |
| `Alkalini_1` | `VARCHAR` | 0.0% | Source attribute `Alkalini_1` (VARCHAR; publisher has not released a separate field definition). |
| `Total_Phos` | `DOUBLE` | 0.0% | Source attribute `Total_Phos` (DOUBLE; publisher has not released a separate field definition). |
| `TKN__mg_L_` | `DOUBLE` | 0.0% | Source attribute `TKN__mg_L_` (DOUBLE; publisher has not released a separate field definition). |
| `E_Coli__MP` | `VARCHAR` | 0.0% | Source attribute `E_Coli__MP` (VARCHAR; publisher has not released a separate field definition). |
| `E_Coli___1` | `VARCHAR` | 0.0% | Source attribute `E_Coli___1` (VARCHAR; publisher has not released a separate field definition). |
| `x` | `DOUBLE` | 0.0% | Source attribute `x` (DOUBLE; publisher has not released a separate field definition). |
| `y` | `DOUBLE` | 0.0% | Source attribute `y` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Creator` | `VARCHAR` | 0.0% | Source attribute `Creator` (VARCHAR; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Editor` | `VARCHAR` | 0.0% | Source attribute `Editor` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Brownsville Public Utilities Board
- **Upstream source:** [https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Resaca_Water_Quality_Samples_Final/FeatureServer/0](https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Resaca_Water_Quality_Samples_Final/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 250
- **PMTiles zoom range:** z8–z8
- **Mirror sync timestamp:** See `updated` in `collection.json`.
