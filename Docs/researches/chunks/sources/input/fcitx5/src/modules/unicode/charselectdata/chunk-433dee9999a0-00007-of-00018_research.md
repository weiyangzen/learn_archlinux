## CHUNK `chunk-433dee9999a0-00007-of-00018` — `sources/input/fcitx5/src/modules/unicode/charselectdata`

### Purpose
This chunk appears to be a large Unicode metadata payload used by Fcitx5’s Unicode/character selector module. It stores searchable annotations and decomposition hints, not executable logic.

### Important symbols / data patterns
- Heavy use of compatibility/decomposition tags:
  - `<square>`, `<font>`, `<wide>`, `<narrow>`, `<vertical>`, `<small>`, `<super>`, `<sub>`
  - Arabic shaping tags: `<isolated>`, `<final>`, `<initial>`, `<medial>`
- Mixed content types:
  - Hex codepoint sequences (`0644 0627`, etc.)
  - Human-readable glossary notes (“known defect”, “mapping change removed original source”, script/orthography usage notes)
  - Script-specific transliteration/exegesis entries (Arabic forms, CJK compatibility, Egyptian hieroglyph glosses, Anatolian/Duployan shorthand notes, etc.)
- Contains many NUL-separated strings and binary-looking offsets, suggesting a packed index/table format rather than plain text.

### Dependencies and integration role
- Likely generated from Unicode database sources (names, compatibility mappings, script notes) and consumed by `fcitx5` Unicode module for:
  - character lookup by aliases/keywords
  - decomposition display
  - script/usage hints in UI
- No runtime algorithm here; this is reference data that other module code parses.

### Risks / maintenance concerns
- **Version drift:** Unicode updates can invalidate mappings/comments.
- **Parser fragility:** Embedded binary/NUL segments make ad-hoc editing risky.
- **Search noise:** Extremely verbose cross-script notes may hurt ranking/precision.
- **Encoding hazards:** Non-ASCII/transliteration-heavy content can be corrupted by wrong tooling.

### Study notes
- Treat this as generated artifact; prefer regenerating over manual edits.
- If debugging lookup issues, focus on parser/indexer expectations for tag tokens and NUL-delimited records.
- Verify whether comments like “known defect” are intentionally mirrored from Unicode nameslists (expected, not local errors).
