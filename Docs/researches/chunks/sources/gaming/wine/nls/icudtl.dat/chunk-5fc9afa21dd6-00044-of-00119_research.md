### `sources/gaming/wine/nls/icudtl.dat` (chunk `chunk-5fc9afa21dd6-00044-of-00119`)

- **Purpose (inferred):** Binary ICU data payload used for Unicode/locale behavior (normalization, collation, character properties, casing, script/locale tables) in Wine’s NLS path.
- **What this chunk shows:** Mostly non-text binary with large repeated fixed-width table patterns, long serialized mapping regions, and trailing zero-padded/index-like blocks. This is consistent with compiled lookup/trie/table data, not source code.
- **Important symbols/config in this chunk:** No named symbols or textual config keys are visible here. The meaningful “structure” is offsets/ranges/serialized tables embedded in binary form.
- **Dependencies:** Runtime ICU consumers in Wine (and possibly Chromium-origin ICU loader expectations for `icudtl.dat`) that decode this exact binary layout/version.
- **Integration role:** Treated as a **runtime data asset** under `nls/`; loaded by Unicode/localization code paths rather than compiled as normal code.
- **Risks:** Any byte-level change can invalidate internal offsets/tables and cause subtle or catastrophic failures (wrong sorting/casing/regex/locale behavior, loader failure, or crashes).
- **Study notes:** For actionable reverse-inspection, use whole-file tools (`icupkg -l`, ICU version/header parsers, checksum comparison against upstream). This chunk alone is insufficient to recover high-level table names safely.
