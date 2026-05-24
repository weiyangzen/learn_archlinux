## CHUNK Notes — `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_ucd.c` (bytes 0–262144)

**Purpose**
- Auto-generated PCRE2 Unicode Character Database payload (`GenerateUcd.py`), not handwritten logic.
- Supplies compact lookup tables for Unicode properties, case mapping, script/script-extension, grapheme/bidi class, and digit-set validation.

**Important symbols/configuration in this chunk**
- `PRIV(unicode_version) = "16.0.0"`.
- Build/test gates:
  - `#ifndef SUPPORT_UNICODE`: tiny dummy tables to avoid empty object.
  - `#ifndef PCRE2_PCRE2TEST`: excludes large tables for `pcre2test` include mode.
  - `#if PCRE2_CODE_UNIT_WIDTH == 32`: `dummy_ucd_record` for out-of-range code points.
- Key data arrays:
  - `ucd_caseless_sets`, `ucd_turkish_dotted_i_caseset`.
  - `ucd_nocase_ranges`, `ucd_nocase_ranges_size`.
  - `ucd_digit_sets`.
  - `ucd_script_sets`, `ucd_boolprop_sets`.
  - Main index tables: `ucd_records`, `ucd_stage1`, `ucd_stage2`.
- `ucd_record` layout is documented inline and must match `pcre2_internal.h`.

**Dependencies**
- Internal headers/macros/types: `pcre2_internal.h`, `ucd_record`, `PRIV(...)`, `NOTACHAR`, `UCD_BIDICLASS_SHIFT`.
- Property enums/bitset sizing from UCP definitions (e.g., `pcre2_ucp.h` constants referenced in comments).

**Integration role**
- This is foundational data for runtime Unicode property resolution in PCRE2 (e.g., property classes, case-insensitive matching, script-aware behavior, and digit consistency checks).
- `ucd_stage1` + `ucd_stage2` implement two-stage compressed mapping from code point to `ucd_record` index.

**Risks / maintenance concerns**
- High coupling across tables via numeric offsets and packed bitfields; manual edits are unsafe.
- Unicode upgrades require regeneration and field-size compatibility checks (explicitly called out in comments).
- Mismatch between generated table assumptions and header definitions can cause silent misclassification.
- This chunk is partial (`00001-of-00002`), so full table completeness/terminators are not visible here.

**Study notes**
- Read this as a data schema artifact, not algorithmic code.
- To understand behavior, trace how consumers decode:
  1. code point → `stage1` block,
  2. block + low bits → `stage2` entry,
  3. entry → `ucd_records` row + offsets into script/bool/case tables.
- For safe changes, inspect `maint/GenerateUcd.py` and regenerate rather than patching C tables directly.
