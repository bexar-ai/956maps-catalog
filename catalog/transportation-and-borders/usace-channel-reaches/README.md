# USACE National Channel Framework — Brownsville Ship Channel, Brazos Santiago Pass & GIWW Lines

**[Open in data browser](https://956maps.com/#/transportation-and-borders/usace-channel-reaches/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. Army Corps of Engineers (USACE) National Channel Framework navigation channel lines covering the 17-mile Brownsville Ship Channel (being deepened from 42 ft to 52 ft for Rio Grande LNG), Brazos Santiago Pass adjacent to Starbase/Boca Chica, Port Isabel Channel, Harlingen Channel, and Gulf Intracoastal Waterway (GIWW).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-channel-reaches/usace-channel-reaches.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `channellineidpk` | `VARCHAR` | 1.21% | channelLineIDPK (source field `channellineidpk`). |
| `channellinetype` | `VARCHAR` | 0.0% | channelLineType (source field `channellinetype`). |
| `depthclassification` | `DOUBLE` | 100.0% | depthClassification (source field `depthclassification`). |
| `depthdatum` | `DOUBLE` | 100.0% | depthDatum (source field `depthdatum`). |
| `depthuom` | `DOUBLE` | 100.0% | depthUOM (source field `depthuom`). |
| `mediaidfk` | `VARCHAR` | 0.0% | mediaIDFK (source field `mediaidfk`). |
| `sdsfeaturedescription` | `VARCHAR` | 0.0% | sdsFeatureDescription (source field `sdsfeaturedescription`). |
| `sdsfeaturename` | `VARCHAR` | 6.25% | sdsFeatureName (source field `sdsfeaturename`). |
| `sdsid` | `VARCHAR` | 0.0% | sdsID (source field `sdsid`). |
| `sdsmetadataid` | `VARCHAR` | 0.0% | sdsMetadataID (source field `sdsmetadataid`). |
| `statusdate` | `DOUBLE` | 100.0% | statusDate (source field `statusdate`). |
| `se_anno_cad_data` | `INTEGER` | 100.0% | Source attribute `se_anno_cad_data` (VARCHAR; publisher has not released a separate field definition). |
| `channelareaidfk` | `DOUBLE` | 100.0% | Source attribute `channelareaidfk` (INTEGER; publisher has not released a separate field definition). |
| `channelreachidfk` | `DOUBLE` | 100.0% | Source attribute `channelreachidfk` (INTEGER; publisher has not released a separate field definition). |
| `stationlinevalue` | `DOUBLE` | 100.0% | Source attribute `stationlinevalue` (INTEGER; publisher has not released a separate field definition). |
| `sourceagency` | `VARCHAR` | 0.0% | Source attribute `sourceagency` (VARCHAR; publisher has not released a separate field definition). |
| `sourceprojection` | `VARCHAR` | 0.0% | SOURCEPROJECTION (source field `sourceprojection`). |
| `dateuploaded` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `dateuploaded` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `usacedistrictcode` | `VARCHAR` | 0.0% | Source attribute `usacedistrictcode` (VARCHAR; publisher has not released a separate field definition). |
| `dateloadedenterprise` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `dateloadedenterprise` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers (USACE eHydro)
- **Upstream source:** [https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/National_Channel_Framework/FeatureServer/0](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/National_Channel_Framework/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `496`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
