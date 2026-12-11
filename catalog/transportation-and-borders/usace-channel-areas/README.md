# USACE National Channel Framework — Federal Navigation Channel Areas (Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/usace-channel-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USACE National Channel Framework federally maintained navigation channel area polygons for the Brownsville Ship Channel, Brazos Santiago Pass, Port Isabel, Harlingen, and GIWW reaches.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-areas/usace-channel-areas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `channelareaidpk` | `VARCHAR` | 0.0% | channelAreaIDPK (source field `channelareaidpk`). |
| `sdsfeaturedescription` | `DOUBLE` | 100.0% | sdsFeatureDescription (source field `sdsfeaturedescription`). |
| `mediaidfk` | `VARCHAR` | 0.0% | mediaIDFK (source field `mediaidfk`). |
| `sdsid` | `VARCHAR` | 0.0% | sdsID (source field `sdsid`). |
| `sdsmetadataid` | `VARCHAR` | 0.0% | sdsMetadataID (source field `sdsmetadataid`). |
| `sourceprojection` | `VARCHAR` | 0.0% | SourceProjection (source field `sourceprojection`). |
| `se_anno_cad_data` | `INTEGER` | 100.0% | SE_ANNO_CAD_DATA (source field `se_anno_cad_data`). |
| `sdsfeaturename` | `VARCHAR` | 0.0% | SDSFEATURENAME (source field `sdsfeaturename`). |
| `sourceagency` | `VARCHAR` | 0.0% | SOURCEAGENCY (source field `sourceagency`). |
| `dateuploaded` | `TIMESTAMP WITH TIME ZONE` | 0.0% | DATEUPLOADED (source field `dateuploaded`). |
| `usacedistrictcode` | `VARCHAR` | 0.0% | usaceDistrictCode (source field `usacedistrictcode`). |
| `sourcedatalocation` | `VARCHAR` | 0.0% | Source attribute `sourcedatalocation` (VARCHAR; publisher has not released a separate field definition). |
| `datenotified` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `datenotified` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `dateloadedenterprise` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `dateloadedenterprise` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `projectedarea` | `DOUBLE` | 0.0% | projectedArea (source field `projectedarea`). |
| `areasizeuom` | `VARCHAR` | 0.0% | areaSizeUom (source field `areasizeuom`). |
| `channelcategory` | `VARCHAR` | 0.0% | channelCategory (source field `channelcategory`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers (USACE eHydro)
- **Upstream source:** [https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/National_Channel_Framework/FeatureServer/1](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/National_Channel_Framework/FeatureServer/1)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `26`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
