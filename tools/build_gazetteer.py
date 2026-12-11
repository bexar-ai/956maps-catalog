#!/usr/bin/env python3
"""Build a STAC Gazetteer v1.0.0 cloud-native search index for Cameron County (956maps).

Produces a byte-wise UTF-8 sorted Parquet file (`cameron-gazetteer.parquet`) with
small row groups (2,048 rows) for sub-50ms browser HTTP Range binary search via
hyparquet, plus a STAC 1.1.0 Collection conforming to:
  https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json

Run:
  uv run --python 3.13 tools/build_gazetteer.py
"""

import hashlib
import json
import re
import struct
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
CATALOG_ROOT = ROOT / "catalog"
SUBCATALOG = "civic-and-boundaries"
COLLECTION_ID = "cameron-gazetteer"
COLLECTION_DIR = CATALOG_ROOT / SUBCATALOG / COLLECTION_ID
PARQUET_PATH = COLLECTION_DIR / f"{COLLECTION_ID}.parquet"
CURATED_PLACES_PATH = Path("/Users/isaaccorley/github/956maps/public/data/cameron_places.json")

ROW_GROUP_ROWS = 4096
CAMERON_BBOX = [-97.92, 25.82, -97.10, 26.44]

KEEP_NORM_RE = re.compile(r"[^\w '-]", re.UNICODE)
WHITESPACE_RE = re.compile(r"\s+")

UPPER_TOKENS = {
    "TX", "US", "FM", "SH", "IH", "LP", "PR", "CR", "BR", "ISD", "CISD",
    "I.S.D.", "N", "S", "E", "W", "NE", "NW", "SE", "SW", "II", "III", "IV",
    "UTB", "UTRGV", "TSC", "TSTC", "SPI", "NASA", "FAA", "LNG", "EMS", "JP",
}


def normalize_gazetteer_name(text: str) -> str:
    """Exact stac-gazetteer nfd-strip-marks-lower/1 normalization.

    NFD -> strip combining marks (Unicode category M*) -> lowercase
    -> keep only [\\p{L}\\p{N} '-] -> collapse whitespace -> trim.
    """
    nfd = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in nfd if not unicodedata.category(ch).startswith("M"))
    lowered = stripped.lower()
    cleaned = "".join(
        ch if (ch.isalnum() or ch in (" ", "'", "-")) else " "
        for ch in lowered
    )
    return WHITESPACE_RE.sub(" ", cleaned).strip()


def smart_title(text: str) -> str:
    """Convert ALL-CAPS civic/address text to clean Title Case preserving acronyms."""
    s = WHITESPACE_RE.sub(" ", (text or "").strip())
    if not s:
        return ""
    if any(ch.islower() for ch in s):
        return s
    parts: list[str] = []
    for tok in s.split(" "):
        clean_tok = tok.strip(",.")
        if clean_tok.upper() in UPPER_TOKENS:
            parts.append(tok.upper())
        elif re.match(r"^\d+(ST|ND|RD|TH)$", clean_tok, re.IGNORECASE):
            parts.append(tok.lower())
        elif "'" in tok:
            sub = tok.split("'")
            parts.append("'".join(p.capitalize() if p else "" for p in sub))
        else:
            parts.append(tok.capitalize())
    return " ".join(parts)


def valid_bbox(xmin: Any, ymin: Any, xmax: Any, ymax: Any) -> tuple[float, float, float, float] | None:
    try:
        x0, y0, x1, y1 = float(xmin), float(ymin), float(xmax), float(ymax)
    except (TypeError, ValueError):
        return None
    if not (-98.5 <= x0 <= x1 <= -96.5 and 25.4 <= y0 <= y1 <= 26.8):
        return None
    return (round(x0, 6), round(y0, 6), round(x1, 6), round(y1, 6))


def sha256_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return "1220" + h.hexdigest()


def read_parquet_footer_metadata_bytes(path: Path) -> int:
    with path.open("rb") as f:
        f.seek(-8, 2)
        tail = f.read(8)
    if tail[4:] != b"PAR1":
        raise ValueError(f"{path} does not end with PAR1 magic")
    thrift_len = struct.unpack("<I", tail[:4])[0]
    return int(thrift_len) + 8


def collect_rows() -> list[dict[str, Any]]:
    con = duckdb.connect()
    rows: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, int, str]] = set()
    seen_addr_norm: set[str] = set()

    def add_row(
        *,
        name: str,
        level: int,
        feature_id: str,
        source: str,
        bbox: tuple[float, float, float, float] | None,
        parent_name: str | None = None,
        feature_class: str = "place",
        alt_of: str | None = None,
        dedupe_addr: bool = False,
    ) -> None:
        clean_name = WHITESPACE_RE.sub(" ", (name or "").strip())
        if not clean_name or bbox is None:
            return
        name_norm = normalize_gazetteer_name(clean_name)
        if len(name_norm) < 2:
            return
        parent = WHITESPACE_RE.sub(" ", (parent_name or "").strip()) or None
        if dedupe_addr:
            if name_norm in seen_addr_norm:
                return
            seen_addr_norm.add(name_norm)
        key = (name_norm, level, (parent or "").lower())
        if key in seen_keys:
            return
        seen_keys.add(key)
        rows.append({
            "name": clean_name,
            "name_norm": name_norm,
            "level": int(level),
            "feature_id": str(feature_id),
            "bbox": {
                "xmin": float(bbox[0]),
                "ymin": float(bbox[1]),
                "xmax": float(bbox[2]),
                "ymax": float(bbox[3]),
            },
            "country": "US",
            "parent_name": parent,
            "source": source,
            "class": feature_class,
            "alt_of": alt_of,
        })

    # 1. Level 0: Municipalities & CDPs
    p = CATALOG_ROOT / "civic-and-boundaries/cameron-cities-2026/cameron-cities-2026.parquet"
    for oid, city, bbox in con.execute(f"SELECT OBJECTID, CITY, bbox FROM read_parquet('{p}')").fetchall():
        if not city or not bbox:
            continue
        add_row(
            name=smart_title(str(city)),
            level=0,
            feature_id=f"city-{oid}",
            source="cameron-cities-2026",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Cameron County, TX",
            feature_class="city",
        )

    p = CATALOG_ROOT / "civic-and-boundaries/census-tiger-cameron-cdps/census-tiger-cameron-cdps.parquet"
    for geoid, name, bbox in con.execute(f"SELECT GEOID, BASENAME, bbox FROM read_parquet('{p}')").fetchall():
        if not name or not bbox:
            continue
        add_row(
            name=str(name).strip(),
            level=0,
            feature_id=f"cdp-{geoid}",
            source="census-tiger-cameron-cdps",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Cameron County, TX",
            feature_class="cdp",
        )

    # 2. Level 1: ZIP codes, School Districts, Colonias, Subdivisions
    p = CATALOG_ROOT / "civic-and-boundaries/census-tiger-cameron-zctas/census-tiger-cameron-zctas.parquet"
    for zcta, bbox in con.execute(f"SELECT ZCTA5, bbox FROM read_parquet('{p}')").fetchall():
        if not zcta or not bbox:
            continue
        add_row(
            name=f"ZIP {zcta}",
            level=1,
            feature_id=f"zip-{zcta}",
            source="census-tiger-cameron-zctas",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Cameron County, TX",
            feature_class="zip",
        )
        add_row(
            name=str(zcta),
            level=1,
            feature_id=f"zip-{zcta}-num",
            source="census-tiger-cameron-zctas",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Cameron County, TX",
            feature_class="zip",
            alt_of=f"zip-{zcta}",
        )

    p = CATALOG_ROOT / "civic-and-boundaries/cameron-school-districts/cameron-school-districts.parquet"
    for idx_i, (sd, bbox) in enumerate(con.execute(f"SELECT School_Dis, bbox FROM read_parquet('{p}')").fetchall()):
        if not sd or not bbox:
            continue
        clean_sd = smart_title(str(sd).replace("I.S.D.", "ISD"))
        add_row(
            name=clean_sd,
            level=1,
            feature_id=f"isd-{idx_i}",
            source="cameron-school-districts",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Cameron County, TX",
            feature_class="school_district",
        )

    p = CATALOG_ROOT / "economy-and-housing/tx-oag-colonias-2020/tx-oag-colonias-2020.parquet"
    for mnum, nm, bbox in con.execute(f"SELECT MNUMBER, COMM_NM, bbox FROM read_parquet('{p}')").fetchall():
        if not nm or not bbox:
            continue
        add_row(
            name=smart_title(str(nm)),
            level=1,
            feature_id=f"colonia-{mnum or nm}",
            source="tx-oag-colonias-2020",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Colonia · Cameron County",
            feature_class="colonia",
        )

    p = CATALOG_ROOT / "parcels-and-property/cob-subdivisions/cob-subdivisions.parquet"
    for subname, xmin, ymin, xmax, ymax in con.execute(f"""
        SELECT trim(SUBNAME), min(bbox.xmin), min(bbox.ymin), max(bbox.xmax), max(bbox.ymax)
        FROM read_parquet('{p}')
        WHERE SUBNAME IS NOT NULL AND length(trim(SUBNAME)) >= 3
        GROUP BY trim(SUBNAME)
    """).fetchall():
        add_row(
            name=smart_title(str(subname)),
            level=1,
            feature_id=f"cob-sub-{normalize_gazetteer_name(str(subname))[:40]}",
            source="cob-subdivisions",
            bbox=valid_bbox(xmin, ymin, xmax, ymax),
            parent_name="Brownsville, TX",
            feature_class="subdivision",
        )

    p = CATALOG_ROOT / "parcels-and-property/harlingen-subdivisions/harlingen-subdivisions.parquet"
    for oid, nm, bbox in con.execute(f"SELECT OBJECTID, Name, bbox FROM read_parquet('{p}') WHERE Name IS NOT NULL").fetchall():
        add_row(
            name=smart_title(str(nm)),
            level=1,
            feature_id=f"har-sub-{oid}",
            source="harlingen-subdivisions",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Harlingen, TX",
            feature_class="subdivision",
        )

    # 3. Level 2: Curated landmarks/places + Civic POIs (schools, parks, hospitals, police, buildings, markers, airports)
    if CURATED_PLACES_PATH.exists():
        for idx_i, pl in enumerate(json.loads(CURATED_PLACES_PATH.read_text())):
            b = pl.get("b")
            c = pl.get("c")
            if b and len(b) == 4:
                bb = valid_bbox(b[0], b[1], b[2], b[3])
            elif c and len(c) == 2:
                bb = valid_bbox(c[0], c[1], c[0], c[1])
            else:
                bb = None
            k = str(pl.get("k") or "landmark")
            lvl = 0 if k in ("city", "cdp") else (1 if k in ("zip", "colonia", "commissioner", "school_district") else 2)
            add_row(
                name=str(pl.get("n") or ""),
                level=lvl,
                feature_id=str(pl.get("id") or f"curated-{idx_i}"),
                source="cameron-places",
                bbox=bb,
                parent_name=str(pl.get("sub") or "Cameron County, TX"),
                feature_class=k,
            )

    p = CATALOG_ROOT / "civic-and-boundaries/tea-cameron-schools/tea-cameron-schools.parquet"
    for sid, nm, dist, bbox in con.execute(f"SELECT id, name, district_name, bbox FROM read_parquet('{p}') WHERE name IS NOT NULL").fetchall():
        add_row(
            name=str(nm).strip(),
            level=2,
            feature_id=f"school-{sid}",
            source="tea-cameron-schools",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name=str(dist or "Cameron County"),
            feature_class="school",
        )

    p = CATALOG_ROOT / "civic-and-boundaries/cameron-county-buildings/cameron-county-buildings.parquet"
    for bid, desc, city, bbox in con.execute(f"SELECT BUILDID, Building_Description, CITY, bbox FROM read_parquet('{p}') WHERE Building_Description IS NOT NULL").fetchall():
        add_row(
            name=smart_title(str(desc)),
            level=2,
            feature_id=f"cc-bldg-{bid}",
            source="cameron-county-buildings",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name=smart_title(str(city or "Cameron County")),
            feature_class="civic",
        )

    p = CATALOG_ROOT / "civic-and-boundaries/cob-city-facilities/cob-city-facilities.parquet"
    for idx_i, (oid, nm, bbox) in enumerate(con.execute(f"SELECT OBJECTID, Name, bbox FROM read_parquet('{p}') WHERE Name IS NOT NULL AND trim(Name) <> ''").fetchall()):
        if not bbox:
            continue
        add_row(
            name=smart_title(str(nm)),
            level=2,
            feature_id=f"cob-fac-{int(oid) if oid is not None else idx_i}",
            source="cob-city-facilities",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Brownsville, TX",
            feature_class="civic",
        )

    p = CATALOG_ROOT / "civic-and-boundaries/cob-historical-markers/cob-historical-markers.parquet"
    for mnum, nm, bbox in con.execute(f"SELECT MarkerNum, NAME, bbox FROM read_parquet('{p}') WHERE NAME IS NOT NULL").fetchall():
        add_row(
            name=str(nm).strip(),
            level=2,
            feature_id=f"hist-{mnum or normalize_gazetteer_name(str(nm))[:24]}",
            source="cob-historical-markers",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Brownsville, TX",
            feature_class="historic",
        )

    for rel, col_name, parent, fclass, prefix in [
        ("environment-and-water/cob-parks-boundaries/cob-parks-boundaries.parquet", "adtn_nam", "Brownsville, TX", "park", "cob-park"),
        ("environment-and-water/harlingen-parks/harlingen-parks.parquet", "City_Parks", "Harlingen, TX", "park", "har-park"),
        ("safety-and-emergency/cameron-hospitals/cameron-hospitals.parquet", "name", "Cameron County, TX", "hospital", "hosp"),
        ("safety-and-emergency/cameron-police-stations/cameron-police-stations.parquet", "name", "Cameron County, TX", "civic", "police"),
        ("transportation-and-borders/faa-airports-heliports/faa-airports-heliports.parquet", "NAME", "Cameron County, TX", "airport", "faa"),
    ]:
        p = CATALOG_ROOT / rel
        for idx_i, (nm, bbox) in enumerate(con.execute(f'SELECT "{col_name}", bbox FROM read_parquet(\'{p}\') WHERE "{col_name}" IS NOT NULL').fetchall()):
            add_row(
                name=smart_title(str(nm)),
                level=2,
                feature_id=f"{prefix}-{idx_i}",
                source=rel.split("/")[1],
                bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
                parent_name=parent,
                feature_class=fclass,
            )

    # 4. Level 2: Aggregated street names from cameron-address-points (enables street-only search)
    p_addr = CATALOG_ROOT / "civic-and-boundaries/cameron-address-points/cameron-address-points.parquet"
    street_rows = con.execute(f"""
        WITH parts AS (
            SELECT
                trim(concat_ws(' ',
                    nullif(trim(PREDIR), ''),
                    nullif(trim(NEWSTNAME), ''),
                    nullif(trim(NEWSTTYPE), ''),
                    nullif(trim(SUF_DIR), '')
                )) AS street_name,
                coalesce(nullif(trim(City_Post_), ''), nullif(trim(community), ''), 'Cameron County') AS city,
                bbox
            FROM read_parquet('{p_addr}')
            WHERE NEWSTNAME IS NOT NULL AND trim(NEWSTNAME) <> ''
        )
        SELECT
            street_name,
            city,
            min(bbox.xmin),
            min(bbox.ymin),
            max(bbox.xmax),
            max(bbox.ymax)
        FROM parts
        WHERE length(street_name) >= 3
        GROUP BY street_name, city
    """).fetchall()
    for idx_i, (st, city, x0, y0, x1, y1) in enumerate(street_rows):
        st_title = smart_title(str(st))
        city_title = smart_title(str(city))
        add_row(
            name=f"{st_title}, {city_title}",
            level=2,
            feature_id=f"street-{idx_i}",
            source="cameron-address-points",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name=f"{city_title}, TX",
            feature_class="street",
        )

    # 5. Level 3: Authoritative 9-1-1 Address Points (177k rows)
    addr_rows = con.execute(f"""
        SELECT
            trim(address) AS addr,
            coalesce(nullif(trim(City_Post_), ''), nullif(trim(community), '')) AS city,
            nullif(trim(zipcode), '') AS zip,
            coalesce(nullif(trim(TAXID), ''), 'a911-' || row_number() OVER ()) AS fid,
            bbox
        FROM read_parquet('{p_addr}')
        WHERE address IS NOT NULL AND trim(address) <> ''
    """).fetchall()
    seen_street_addr_norm: set[str] = set()
    for addr, city, zipcode, fid, bbox in addr_rows:
        if not bbox:
            continue
        addr_title = smart_title(str(addr))
        seen_street_addr_norm.add(normalize_gazetteer_name(addr_title))
        city_title = smart_title(str(city)) if city else ""
        z = str(zipcode).strip()[:5] if zipcode else ""
        if city_title and z:
            display = f"{addr_title}, {city_title}, TX {z}"
            parent = f"{city_title}, TX {z}"
        elif city_title:
            display = f"{addr_title}, {city_title}, TX"
            parent = f"{city_title}, TX"
        else:
            display = f"{addr_title}, Cameron County, TX"
            parent = "Cameron County, TX"
        add_row(
            name=display,
            level=3,
            feature_id=str(fid),
            source="cameron-address-points",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name=parent,
            feature_class="address",
            dedupe_addr=True,
        )

    # 6. Level 3 supplement: Unique CAD parcel situs addresses not in 911 address points
    p_cad = CATALOG_ROOT / "parcels-and-property/cameron-cad-parcels-2026/cameron-cad-parcels-2026.parquet"
    cad_rows = con.execute(f"""
        WITH built AS (
            SELECT
                trim(concat_ws(' ',
                    nullif(trim(situsno), ''),
                    nullif(trim(sitpfx), ''),
                    nullif(trim(sitstr), ''),
                    nullif(trim(sitsfx), '')
                )) AS street_addr,
                nullif(trim(sitcity), '') AS city,
                nullif(trim(sitzip), '') AS zip,
                CAST(prop_id AS VARCHAR) AS pid,
                bbox
            FROM read_parquet('{p_cad}')
            WHERE situsno IS NOT NULL AND trim(situsno) <> ''
              AND sitstr IS NOT NULL AND trim(sitstr) <> ''
        )
        SELECT
            any_value(street_addr),
            any_value(city),
            any_value(zip),
            any_value(pid),
            min(bbox.xmin), min(bbox.ymin), max(bbox.xmax), max(bbox.ymax)
        FROM built
        WHERE regexp_matches(street_addr, '^[0-9]+\\s+[A-Za-z]')
        GROUP BY upper(street_addr)
    """).fetchall()
    for addr, city, zipcode, pid, x0, y0, x1, y1 in cad_rows:
        addr_title = smart_title(str(addr))
        street_norm = normalize_gazetteer_name(addr_title)
        if street_norm in seen_street_addr_norm:
            continue
        seen_street_addr_norm.add(street_norm)
        city_title = smart_title(str(city)) if city else ""
        z = str(zipcode).strip()[:5] if zipcode else ""
        if city_title and z:
            display = f"{addr_title}, {city_title}, TX {z}"
            parent = f"{city_title}, TX {z}"
        elif city_title:
            display = f"{addr_title}, {city_title}, TX"
            parent = f"{city_title}, TX"
        else:
            display = f"{addr_title}, Cameron County, TX"
            parent = "Cameron County, TX"
        add_row(
            name=display,
            level=3,
            feature_id=f"cad-{pid}",
            source="cameron-cad-parcels-2026",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name=parent,
            feature_class="address",
            dedupe_addr=True,
        )

    # Sort strictly by UTF-8 byte order on name_norm, then level, then name
    rows.sort(key=lambda r: (r["name_norm"].encode("utf-8"), r["level"], r["name"].encode("utf-8")))
    return rows


def write_gazetteer(rows: list[dict[str, Any]]) -> dict[str, Any]:
    COLLECTION_DIR.mkdir(parents=True, exist_ok=True)

    # Verify strict non-decreasing UTF-8 byte order
    prev = b""
    for idx_i, r in enumerate(rows):
        cur = r["name_norm"].encode("utf-8")
        if cur < prev:
            raise AssertionError(f"Sort order violation at row {idx_i}: {cur!r} < {prev!r}")
        prev = cur

    bbox_type = pa.struct([
        pa.field("xmin", pa.float32(), nullable=False),
        pa.field("ymin", pa.float32(), nullable=False),
        pa.field("xmax", pa.float32(), nullable=False),
        pa.field("ymax", pa.float32(), nullable=False),
    ])
    schema = pa.schema([
        pa.field("name", pa.string(), nullable=False),
        pa.field("name_norm", pa.string(), nullable=False),
        pa.field("level", pa.int32(), nullable=False),
        pa.field("feature_id", pa.string(), nullable=False),
        pa.field("bbox", bbox_type, nullable=False),
        pa.field("country", pa.string(), nullable=False),
        pa.field("parent_name", pa.string(), nullable=True),
        pa.field("source", pa.string(), nullable=False),
        pa.field("class", pa.string(), nullable=False),
        pa.field("alt_of", pa.string(), nullable=True),
    ])

    table = pa.Table.from_pydict(
        {
            "name": [r["name"] for r in rows],
            "name_norm": [r["name_norm"] for r in rows],
            "level": [r["level"] for r in rows],
            "feature_id": [r["feature_id"] for r in rows],
            "bbox": [r["bbox"] for r in rows],
            "country": [r["country"] for r in rows],
            "parent_name": [r["parent_name"] for r in rows],
            "source": [r["source"] for r in rows],
            "class": [r["class"] for r in rows],
            "alt_of": [r["alt_of"] for r in rows],
        },
        schema=schema,
    )

    pq.write_table(
        table,
        PARQUET_PATH,
        compression="zstd",
        compression_level=3,
        row_group_size=ROW_GROUP_ROWS,
        use_dictionary=["level", "country", "parent_name", "source", "class"],
        write_statistics=["name_norm"],
        write_page_index=False,
    )

    pf = pq.ParquetFile(PARQUET_PATH)
    num_rgs = pf.metadata.num_row_groups
    file_size = PARQUET_PATH.stat().st_size
    footer_bytes = read_parquet_footer_metadata_bytes(PARQUET_PATH)
    checksum = sha256_multihash(PARQUET_PATH)

    # Verify row-group min/max statistics exist and ascend byte-wise
    prev_min = b""
    for rg_i in range(num_rgs):
        col_meta = pf.metadata.row_group(rg_i).column(1)  # name_norm
        stats = col_meta.statistics
        if stats is None or not stats.has_min_max:
            raise AssertionError(f"Row group {rg_i} missing name_norm min/max statistics")
        rg_min = str(stats.min).encode("utf-8")
        if rg_min < prev_min:
            raise AssertionError(f"Row group {rg_i} min {rg_min!r} < prev {prev_min!r}")
        prev_min = rg_min

    levels = sorted({r["level"] for r in rows})
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    table_columns = [
        {"name": "name", "type": "string", "description": "Display name or formatted street address."},
        {"name": "name_norm", "type": "string", "description": "Normalized sort key (nfd-strip-marks-lower/1), sorted byte-wise UTF-8 ascending."},
        {"name": "level", "type": "int32", "description": "Gazetteer hierarchy level: 0=municipality/CDP, 1=ZIP/ISD/colonia/subdivision, 2=street/civic POI, 3=street address."},
        {"name": "feature_id", "type": "string", "description": "Stable feature identifier from the source layer."},
        {"name": "bbox", "type": "struct", "description": "WGS84 (EPSG:4326) bounding box struct {xmin, ymin, xmax, ymax} as float32."},
        {"name": "country", "type": "string", "description": "ISO country code (US)."},
        {"name": "parent_name", "type": "string", "description": "Parent municipality, ZIP, or county context for dropdown display."},
        {"name": "source", "type": "string", "description": "Catalog collection ID supplying this gazetteer row."},
        {"name": "class", "type": "string", "description": "Feature class (address, street, city, cdp, colonia, subdivision, school, park, zip, civic, landmark)."},
        {"name": "alt_of", "type": "string", "description": "Primary feature_id when this row is an alternate name alias."},
    ]

    collection = {
        "type": "Collection",
        "stac_version": "1.1.0",
        "stac_extensions": [
            "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json",
            "https://stac-extensions.github.io/table/v1.2.0/schema.json",
            "https://stac-extensions.github.io/file/v2.1.0/schema.json",
            "https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json",
        ],
        "id": COLLECTION_ID,
        "title": "Cameron County Cloud-Native Gazetteer & Address Index",
        "description": (
            "STAC Gazetteer v1.0.0 searchable index of Cameron County, Texas street addresses, "
            "street names, subdivisions, colonias, municipalities, ZIP codes, schools, parks, and "
            "civic landmarks compiled from authoritative county 9-1-1 address points, CAD parcels, "
            "and public municipal layers. Sorted byte-wise UTF-8 on `name_norm` in 2,048-row groups "
            "for zero-server browser prefix search over plain HTTP Range requests."
        ),
        "license": "CC0-1.0",
        "keywords": [
            "gazetteer",
            "geocoding",
            "addresses",
            "Cameron County",
            "Brownsville",
            "Harlingen",
            "Starbase",
            "South Padre Island",
            "stac-gazetteer",
        ],
        "providers": [
            {
                "name": "Cameron County & Local Municipal GIS Agencies",
                "roles": ["producer"],
                "url": "https://www.cameroncountytx.gov/",
            },
            {
                "name": "Isaac Corley",
                "roles": ["host"],
                "url": "https://isaac.earth",
            },
        ],
        "extent": {
            "spatial": {"bbox": [CAMERON_BBOX]},
            "temporal": {"interval": [[now_iso, now_iso]]},
        },
        "updated": now_iso,
        "gazetteer:levels": levels,
        "gazetteer:normalization": "nfd-strip-marks-lower/1",
        "gazetteer:sort": ["name_norm", "level"],
        "table:row_count": len(rows),
        "table:columns": table_columns,
        "assets": {
            "data": {
                "href": f"./{COLLECTION_ID}.parquet",
                "type": "application/vnd.apache.parquet",
                "title": "Cameron County sorted gazetteer index (Parquet)",
                "roles": ["data", "gazetteer-index"],
                "file:size": file_size,
                "file:checksum": checksum,
                "table:row_count": len(rows),
                "table:columns": table_columns,
                "gazetteer:feature_id_column": "feature_id",
                "gazetteer:row_groups": num_rgs,
                "gazetteer:row_group_rows": ROW_GROUP_ROWS,
                "gazetteer:footer_metadata_bytes": footer_bytes,
            }
        },
        "links": [
            {"rel": "root", "href": "../../catalog.json", "type": "application/json"},
            {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
            {"rel": "describedby", "href": "./README.md", "type": "text/markdown", "title": "Collection documentation"},
            {"rel": "agents", "href": "./AGENTS.md", "type": "text/markdown", "title": "Agent query guide"},
            {"rel": "via", "href": "https://www.cameroncountytx.gov/", "type": "text/html", "title": "Cameron County official portal"},
            {"rel": "vcs", "href": "https://github.com/isaaccorley/956maps-catalog", "type": "text/html", "title": "Source repository"},
            {"rel": "issues", "href": "https://github.com/isaaccorley/956maps-catalog/issues", "type": "text/html", "title": "Issue tracker"},
            {"rel": "about", "href": "https://source.coop/isaaccorley/956maps", "type": "text/html", "title": "Source Cooperative hosting page"},
            {"rel": "alternate", "href": f"https://956maps.com/#/{SUBCATALOG}/{COLLECTION_ID}/collection.json", "type": "text/html", "title": "Open in 956maps"},
        ],
    }

    (COLLECTION_DIR / "collection.json").write_text(json.dumps(collection, indent=2, ensure_ascii=False) + "\n")

    readme = f"""# Cameron County Cloud-Native Gazetteer & Address Index

**[Open in data browser](https://956maps.com/#/{SUBCATALOG}/{COLLECTION_ID}/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

Cloud-native [STAC Gazetteer v1.0.0](https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json) index covering **{len(rows):,}** addresses, streets, subdivisions, colonias, municipalities, ZIP codes, schools, parks, and civic landmarks across Cameron County, Texas.

## Index Layout

- **File:** `{COLLECTION_ID}.parquet` ({file_size / 1e6:.2f} MB, ZSTD)
- **Sort:** `name_norm` (byte-wise UTF-8 ascending, `nfd-strip-marks-lower/1`), `level`
- **Row groups:** {num_rgs} row groups of {ROW_GROUP_ROWS:,} rows (avg ~{file_size / max(num_rgs, 1) / 1024:.0f} KB/group)
- **Parquet footer metadata:** {footer_bytes:,} bytes

## Quick Start (DuckDB)

```sql
SELECT name, class, parent_name, bbox
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/{SUBCATALOG}/{COLLECTION_ID}/{COLLECTION_ID}.parquet')
WHERE name_norm >= '1 rocket' AND name_norm < '1 rocket~'
LIMIT 10;
```
"""
    (COLLECTION_DIR / "README.md").write_text(readme)

    agents_md = f"""# {COLLECTION_ID} — Agent Query Guide

- **Parquet URL:** `https://data.source.coop/isaaccorley/956maps/{SUBCATALOG}/{COLLECTION_ID}/{COLLECTION_ID}.parquet`
- **Collection URL:** `https://data.source.coop/isaaccorley/956maps/{SUBCATALOG}/{COLLECTION_ID}/collection.json`
- **Rows:** {len(rows):,} ({num_rgs} row groups × {ROW_GROUP_ROWS} rows)
- **Sort guarantee:** Strictly ascending byte-wise UTF-8 on `name_norm` (`nfd-strip-marks-lower/1`). Use prefix range predicates `name_norm >= '<prefix>' AND name_norm < '<prefix>~'` so row-group min/max pruning reads a single row group.
- **Coordinates:** `bbox` struct (`xmin`, `ymin`, `xmax`, `ymax`) in WGS84 (`EPSG:4326`).
"""
    (COLLECTION_DIR / "AGENTS.md").write_text(agents_md)

    return {
        "rows": len(rows),
        "file_size_mb": round(file_size / 1e6, 2),
        "row_groups": num_rgs,
        "avg_rg_kb": round(file_size / max(num_rgs, 1) / 1024, 1),
        "footer_bytes": footer_bytes,
    }


def main() -> None:
    rows = collect_rows()
    stats = write_gazetteer(rows)
    print(f"Built {COLLECTION_ID}: {json.dumps(stats)}")


if __name__ == "__main__":
    main()
