### `sources/base-system/glibc/localedata/charmaps/UTF-8` (chunk `ee0cdc69572d-00007-of-00012`)

- **Purpose**: This chunk is a large slice of glibc’s UTF-8 charmap table, mapping Unicode code points to exact UTF-8 byte sequences plus canonical character names.
- **Observed format/symbols**: Repeated records like ``<U00011000> /xf0/x91/x80/x80 BRAHMI SIGN CANDRABINDU``.  
  Key symbols are:
  - `<U...>`: Unicode scalar value.
  - `/x..` byte list: UTF-8 encoding bytes.
  - Trailing label: Unicode character name used for readability/traceability.
- **Coverage in this chunk**: Starts mid-entry near Old Uyghur and spans many supplementary-plane blocks (historical and complex scripts), including Brahmi-family scripts, Cuneiform (+ numeric/punctuation extensions), Cypro-Minoan, and Egyptian Hieroglyphs. Ends mid-line at `U+1343C`, confirming this is a partial chunk boundary.
- **Dependencies**: Depends on glibc charmap parser behavior and Unicode code point/name definitions. It is consumed by locale build tooling (`localedef`) and encoding conversion paths that rely on the UTF-8 repertoire map.
- **Integration role**: Acts as authoritative data for “which Unicode code points are representable in UTF-8” and how each is byte-encoded inside glibc locale data generation and related charset handling.
- **Risks/quality concerns**:
  - High risk of silent data errors from single-byte/codepoint mistakes in dense tables.
  - Chunk boundaries split lines (seen at start/end), so isolated chunk review cannot validate full-entry integrity.
  - Any missing/duplicated code point in this table can cause locale-generation or conversion regressions for affected scripts.
- **Study notes**:
  - Nearly all entries here are 4-byte UTF-8 (supplementary planes), useful for spotting parser assumptions about multibyte handling.
  - The sequence appears mostly monotonic by code point and grouped by Unicode blocks, which helps diff/review strategy.
  - For follow-up, validate contiguous ranges and boundary continuity with adjacent chunks before concluding correctness.
