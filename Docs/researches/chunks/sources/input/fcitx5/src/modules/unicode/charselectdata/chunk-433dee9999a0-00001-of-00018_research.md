## CHUNK `chunk-433dee9999a0-00001-of-00018` — `sources/input/fcitx5/src/modules/unicode/charselectdata` (bytes `0-262144`)

- **Purpose**
  - Binary data blob for fcitx5 Unicode character selection/search.
  - Stores a large catalog of Unicode character names (e.g., `SPACE`, script letters, symbols, math, arrows, braille, dingbats, etc.), likely for lookup and UI display.

- **Observed structure (from this partial chunk)**
  - Starts with non-text binary bytes that look like headers/offset tables.
  - Followed by many NUL-separated uppercase Unicode names.
  - Names span many blocks/scripts (Latin, Greek, Cyrillic, Arabic, Indic, CJK-adjacent symbols, technical symbols, geometric shapes, braille, etc.).
  - Repeated leading control bytes before names (e.g., `\x07`, `\x1A`, `\x04`) indicate metadata encoding, not plain text-only storage.

- **Important symbols/configuration**
  - No source-code symbols in this chunk; this is data-only.
  - Implicit contract: loader/parser in fcitx5 must decode this exact binary layout (header/index/tag bytes + string table).
  - Character names appear standardized to Unicode naming conventions, suggesting generated data rather than hand-maintained text.

- **Dependencies**
  - Depends on Unicode character name data/version used at generation time.
  - Depends on fcitx5 unicode module parser logic and expected binary format (including endianness/tag semantics).

- **Integration role**
  - Likely the backing dataset for the Unicode module’s character picker/search-by-name.
  - Enables fast offline lookup without querying external Unicode databases at runtime.

- **Risks**
  - **Format fragility:** parser and data generator must remain in sync; any schema drift can break lookup.
  - **Version staleness:** Unicode updates may add/rename relevant entries; stale blob yields incomplete search.
  - **Binary corruption sensitivity:** a single offset/tag error can cascade into bad decoding.
  - **Chunk is partial:** only first segment is visible; full-file indexing/completeness cannot be validated yet.

- **Study notes / next checks**
  - Locate reader/parser code in `src/modules/unicode` to map header fields and control-byte meaning.
  - Confirm how this file is generated (script/tool, Unicode version input).
  - Verify whether tests validate lookup correctness and detect format/version mismatches.

