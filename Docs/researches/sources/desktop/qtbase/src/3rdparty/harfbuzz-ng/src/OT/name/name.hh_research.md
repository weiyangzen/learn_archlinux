# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/name/name.hh

Source group: `group-013992-2aace6f5adb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/name/name.hh`

**Purpose**
- Implements OpenType `name` table handling (`HB_OT_TAG_name`) inside HarfBuzz OT namespace.
- Covers parsing/sanitization, record scoring/selection, subsetting/serialization, and runtime lookup acceleration for localized name strings (family name, style name, etc.).

**Important Symbols / Configuration**
- `hb_ot_name_convert_utf<in_utf_t, out_utf_t>()`: generic UTF transcoder used when overriding/inserting name records; supports length-only pass and NUL-terminated output.
- `NameRecord`:
  - Core table row fields: `platformID`, `encodingID`, `languageID`, `nameID`, `length`, `offset`.
  - `language(face)`: maps platform/language IDs to `hb_language_t` (MS/Mac/AAT paths).
  - `score()`: encoding preference ranking (Unicode 32-bit best, then UTF-16 variants, symbol, Mac Latin ASCII fallback, else `UNSUPPORTED`).
  - `copy(...)`: serializes either original bytes or experimental override bytes; includes UTF-8 -> UTF-16BE conversion for non-Mac platform records.
  - `isUnicode()`, `cmp()`, `sanitize(...)`.
- Comparator helpers:
  - `_hb_ot_name_entry_cmp_key(...)`: compares `name_id` + language, with non-exact language fallback via `hb_language_matches`.
  - `_hb_ot_name_entry_cmp(...)`: extends key compare with `entry_score` and source index.
- `name` table struct:
  - `serialize(...)`, `subset(...)`, `sanitize(...)`, `sanitize_records(...)`.
  - Supports format `0` and validates format `1` in sanitize path, but comments note only format 0 implemented.
- `name::accelerator_t`:
  - Precomputes filtered/sorted `hb_ot_name_entry_t` index for fast lookup.
  - `get_index(name_id, language, width*)` with exact then fallback match.
  - `get_name(idx)` returns raw bytes slice from string pool.
- `HB_EXPERIMENTAL_API` gates override/insert behavior (`name_table_overrides`, `insert_name_records`).

**Dependencies**
- Internal HarfBuzz headers:
  - `hb-open-type.hh` (OT primitives/serialization/sanitization containers).
  - `hb-ot-name-language.hh` (language ID mapping).
  - `hb-aat-layout.hh` (AAT language tag support via `ltag` table).
  - `hb-utf.hh` (UTF iterators/encoders).
- Uses HarfBuzz container/util APIs: `hb_vector_t`, `hb_array_t`, `hb_hashmap_t`, `hb_bytes_t`, `hb_bsearch`, serializer/sanitizer contexts.

**Integration Role**
- Sits on the hot path for client APIs that query OT name strings by `name_id` and preferred language.
- Participates in font subsetting output: filters records by plan flags/language/name IDs, optionally removes or inserts overridden records, writes rebuilt table and string pool.
- Ensures malformed font data is rejected early through sanitize checks before accelerator reads offsets/lengths.

**Risks / Edge Cases**
- Encoding assumptions:
  - Mac platform (`platformID == 1`) overrides are treated as ASCII/UTF-8 passthrough; non-ASCII input risks mismatch vs platform encoding expectations.
- Magic constants and scoring:
  - `UNSUPPORTED = 42` and `score()==10` for Mac Latin are policy-driven; future encoding support changes may require careful re-ranking.
- Partial format support:
  - Sanitize accepts format 1 but implementation notes focus on format 0; behavior for format-1-specific semantics may be limited.
- Memory/error handling:
  - Override path allocates temporary UTF-16BE buffer and relies on snapshot/revert and overflow checks; correctness depends on all failure branches staying symmetric.

**Study Notes**
- Read this with `hb-ot-name-language.hh` to understand language normalization/fallback behavior.
- Trace `subset()` pipeline: filter chain -> retained record map -> optional insert list -> `serialize()` -> per-record `copy()`.
- For runtime behavior, focus on accelerator build step (sort + dedupe by `(name_id, language)` with best score) and fallback match in `get_index()`.

