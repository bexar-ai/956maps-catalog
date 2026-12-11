# Cameron County Cloud-Native Gazetteer & Address Index

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-gazetteer/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

Cloud-native [STAC Gazetteer v1.0.0](https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json) index covering **234,296** addresses, streets, subdivisions, colonias, municipalities, ZIP codes, schools, parks, and civic landmarks across Cameron County, Texas.

## Index Layout

- **File:** `cameron-gazetteer.parquet` (6.82 MB, ZSTD)
- **Sort:** `name_norm` (byte-wise UTF-8 ascending, `nfd-strip-marks-lower/1`), `level`
- **Row groups:** 58 row groups of 4,096 rows (avg ~115 KB/group)
- **Parquet footer metadata:** 51,360 bytes

## Quick Start (DuckDB)

```sql
SELECT name, class, parent_name, bbox
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-gazetteer/cameron-gazetteer.parquet')
WHERE name_norm >= '1 rocket' AND name_norm < '1 rocket~'
LIMIT 10;
```
