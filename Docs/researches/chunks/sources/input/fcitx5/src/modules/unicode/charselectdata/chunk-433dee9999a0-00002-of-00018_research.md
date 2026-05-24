## CHUNK `chunk-433dee9999a0-00002-of-00018` (`sources/input/fcitx5/src/modules/unicode/charselectdata`, bytes 262144–524288)

- **Purpose**
  - This chunk is a dense serialized name table for Unicode characters/symbols, likely consumed by the Fcitx5 Unicode/character-selector module for lookup, search, and display.
  - Content is predominantly uppercase Unicode character names, separated by NULs, with many non-printable prefix bytes before names.

- **Important symbols / configuration patterns**
  - Repeated name families show systematic coverage by Unicode blocks:
    - `BRAILLE PATTERN DOTS-*`
    - extensive arrows/math/Z-notation operators
    - script blocks (Glagolitic, Coptic, Georgian, Tifinagh, Ethiopic, Hangul, Kana, Bopomofo, Yi, etc.)
    - compatibility and presentation blocks (Arabic presentation forms, fullwidth/halfwidth forms, CJK compatibility ideographs)
    - ancient scripts (Linear B/A, Old Persian, Avestan, etc.)
  - Entries like `<CJK Ideograph, First>` / `<..., Last>` and surrogate/private-use range labels indicate range markers, not only ordinary named code points.
  - The leading control byte appears to encode metadata (likely type/category/flags), but exact semantics are not derivable from this chunk alone.

- **Dependencies**
  - Depends on a reader/parser in Fcitx5 that understands:
    - NUL-delimited string records
    - leading control-byte metadata
    - possible range/sentinel records
  - Data appears generated from Unicode database sources, so correctness depends on generator + Unicode version alignment.

- **Integration role**
  - Serves as backend data for Unicode character selection/search in the `unicode` module.
  - Enables script-wide discoverability and name-based search across modern, compatibility, and historic codepoint sets.

- **Risks**
  - Binary-ish flat format is fragile: parser must match exact delimiter/control-byte contract.
  - If Unicode version is outdated, search coverage and names can diverge from current standards.
  - Range/sentinel records (`<..., First/Last>`) can cause wrong UI behavior if treated as regular characters.
  - Large table size can affect startup/load or in-memory search performance if not indexed/cached efficiently.
  - Heavy inclusion of compatibility/presentation forms increases ambiguity in user-facing results.

- **Study notes**
  - Confirm the control-byte mapping by inspecting the loader code for `charselectdata`.
  - Verify whether records are sorted by codepoint and whether binary search/indexing is used.
  - Trace generation pipeline (Unicode source files/scripts) to understand update workflow and version pinning.
  - Check how the module filters non-displayable/range entries before presenting results.
