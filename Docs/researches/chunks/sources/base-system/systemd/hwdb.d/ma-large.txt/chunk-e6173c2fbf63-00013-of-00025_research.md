### `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `chunk-e6173c2fbf63-00013-of-00025`)

- **Purpose**
  - This chunk is part of a large MAC-vendor registry text dump: OUI/MA-L prefixes mapped to organization names and postal address blocks.
  - It is reference data, not executable code.

- **Important symbols / structure**
  - Repeating record pattern:
    - `XX-XX-XX   (hex)    <Org>`
    - `XXXXXX     (base 16) <Org>`
    - 1-3 indented address lines (city/region/postcode/country).
  - Key literals: `(hex)`, `(base 16)`, `Private`.
  - Prefixes are 24-bit OUIs (first 3 bytes of MAC).

- **Dependencies**
  - Depends on consumers that parse this legacy IEEE-style plain-text layout.
  - Practical parser requirements visible from this chunk:
    - tolerate variable whitespace/indentation,
    - support UTF-8 and mojibake/HTML entities (`&amp;`, `Â£Â¬`, accented chars),
    - handle incomplete/missing fields.

- **Integration role**
  - Serves as source data for hardware/vendor identification in system-level device metadata flows (e.g., MAC prefix → vendor labeling in hwdb-derived outputs).
  - This chunk likely feeds generated hwdb artifacts rather than being queried directly at runtime.

- **Risks / data quality issues observed**
  - Inconsistent country codes and address metadata (e.g., same vendor with differing country tags).
  - Duplicate vendor blocks across many OUIs; likely valid but increases normalization burden.
  - Typos/inconsistent casing (`Electornic`, mixed capitalization, malformed locality names).
  - Encoding artifacts and HTML escapes can break strict parsers.
  - Chunk starts/ends mid-stream (partial record at end: `RGB Spe...`), so standalone parsing of this chunk is unsafe without boundary-aware stitching.

- **Study notes**
  - Treat file as semi-structured, not strictly schema-valid.
  - Build parser around record anchors (`(hex)` lines), then attach following indented lines until next anchor.
  - Normalize vendor names/whitespace/country codes only in derived outputs; preserve raw source for traceability.
  - Add tests for edge cases seen here: `Private` records, missing country line, mojibake, duplicated org names, and truncated final record handling.
