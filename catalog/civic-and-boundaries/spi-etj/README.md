# City of South Padre Island Extraterritorial Jurisdiction (ETJ)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/spi-etj/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official SPI Extraterritorial Jurisdiction polygon (Map08_13__26_WFL1 layer 0).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/spi-etj/spi-etj.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ETJ` | `VARCHAR` | 0.0% | Source attribute `ETJ` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |


## Known Upstream Notes

- Upstream City of South Padre Island GIS sliver: the single published ETJ polygon is a narrow 2.26 km × ~18 m boundary-digitizing sliver (`35,899 m²`, lat `26.24411–26.24432°N`, 5 vertices) rather than a full extraterritorial jurisdiction boundary. Do not rely on it as a complete SPI ETJ polygon in spatial joins.

## License & Provenance

- **Producer:** City of South Padre Island GIS
- **Upstream source:** [https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map08_13__26_WFL1/FeatureServer/0](https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map08_13__26_WFL1/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
