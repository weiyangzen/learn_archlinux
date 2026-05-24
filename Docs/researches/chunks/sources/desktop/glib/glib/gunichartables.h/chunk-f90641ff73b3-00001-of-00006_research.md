## CHUNK Notes: `sources/desktop/glib/glib/gunichartables.h` (bytes 0–262144)

### Purpose
- Auto-generated Unicode classification data for GLib (`DO NOT EDIT`, regenerate via `gen-unicode-tables.pl`).
- Encodes per-codepoint Unicode general category values as static lookup tables for fast runtime classification.

### Key symbols / configuration
- `G_UNICODE_DATA_VERSION "17.0.0"`: Unicode dataset version baked into this generated header.
- `G_UNICODE_LAST_CHAR 0x10ffff`: max Unicode scalar handled.
- `G_UNICODE_MAX_TABLE_INDEX 10000`: upper bound for table index indirection (used by lookup logic elsewhere).
- `G_UNICODE_LAST_CHAR_PART1 0x334FF`, `G_UNICODE_LAST_PAGE_PART1 820`: indicates split handling of Unicode range (parted lookup strategy).
- `static const char type_data[][256]`: core table in this chunk.
  - Each row is a 256-codepoint page.
  - Entries are `G_UNICODE_*` category constants (`UPPERCASE_LETTER`, `LOWERCASE_LETTER`, `NON_SPACING_MARK`, `OTHER_SYMBOL`, `UNASSIGNED`, etc.).
  - Page comments (`/* page X, index Y */`) suggest page-level dedup/index mapping.

### Dependencies
- Depends on Unicode category constants/macros (`G_UNICODE_*`) defined elsewhere in GLib headers.
- Depends on generator pipeline (`gen-unicode-tables.pl`) and upstream Unicode data files.
- Runtime consumers (in nearby Unicode code) must implement page/index lookup correctly; this header is data-only.

### Integration role
- Serves as a foundational data source for GLib Unicode APIs that classify characters (letter/mark/number/symbol/punctuation/control/format/separator).
- Optimizes classification by replacing algorithmic category resolution with table lookup.

### Risks / maintenance concerns
- Manual edits are unsafe and will be overwritten.
- Version skew risk: behavior changes when Unicode version changes (`17.0.0` here), which can affect classification-sensitive logic/tests.
- Off-by-one/indexing risks in consumers due to split-range constants and page arithmetic.
- Large static table size implies binary/data footprint tradeoff.
- Contains many `UNASSIGNED` entries; callers must handle these categories explicitly.

### Study notes
- This chunk is only the beginning/partial slice of the file and ends mid-table token; full lookup machinery likely includes additional tables/indirection not visible here.
- To understand end-to-end behavior, next inspect:
  1. Generator script (`gen-unicode-tables.pl`) for table construction/dedup rules.
  2. Consumer lookup code for how codepoint -> page -> `type_data` index is resolved.
  3. Any tests tied to Unicode version upgrades.
