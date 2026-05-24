# Research: sources/input/fcitx5/src/modules/emoji/data/kok.dict

Source group: `group-022605-ebb5b7cdaaef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `km.dict`
- **Purpose**: Khmer emoji keyword dictionary for Fcitx5 emoji lookup.
- **Observed format/symbols**:
  - Binary container: `<u32_le uncompressed_size>` + zlib stream (`78 9c...`).
  - Decompressed payload schema: `<u32 entry_count>` then repeated records:
    - `<u32 emoji_utf8_len><emoji_utf8><u32 keyword_count><u32 kw_len><kw_utf8>...`
  - Entry count: `3610`; decompressed size matches header: `533391`.
- **Dependencies**: zlib decompression + UTF-8 decoding + strict little-endian length parsing.
- **Integration role**: Locale-specific search index for Khmer terms in `src/modules/emoji/data`.
- **Risks**:
  - Any length/count corruption breaks full parse.
  - UTF-8 decode failures or truncated records will fail lookup load.
- **Study notes**: Good reference file for validating parser correctness due to full successful parse and high keyword volume.

### `kn.dict`
- **Purpose**: Kannada emoji keyword dictionary.
- **Observed format/symbols**:
  - Same binary wrapper and record layout as `km.dict`.
  - Entry count: `3610`; decompressed size/header match: `553789`.
  - First record pattern is consistent (`😀` + Kannada keywords).
- **Dependencies**: Same as above (zlib, UTF-8, little-endian u32 parsing).
- **Integration role**: Kannada search terms for emoji candidate retrieval.
- **Risks**:
  - Format is opaque to text tools; accidental text editing will corrupt file.
  - Large payload means offset arithmetic bugs are high-impact.
- **Study notes**: Useful as a “large dictionary” test case for parser performance and correctness.

### `ko.dict`
- **Purpose**: Korean emoji keyword dictionary.
- **Observed format/symbols**:
  - Same encoded structure; zlib stream after 4-byte uncompressed length.
  - Entry count: `3610`; decompressed size/header match: `292554`.
- **Dependencies**: zlib + UTF-8 + binary record parser.
- **Integration role**: Korean keyword matching in emoji module.
- **Risks**:
  - Keyword ordering/duplication changes can affect ranking behavior downstream.
  - Binary format gives low diff readability during review.
- **Study notes**: Smaller decompressed footprint than `km/kn`, good for quick parser sanity checks.

### `kok.dict`
- **Purpose**: Konkani emoji keyword dictionary.
- **Observed format/symbols**:
  - Same wrapper/layout.
  - Entry count: `3608`; decompressed size/header match: `547155`.
- **Dependencies**: Same binary parse stack.
- **Integration role**: Konkani locale search coverage.
- **Risks**:
  - Entry-count skew (`3608` vs many files at `3610`) may indicate intentional locale gaps or data drift.
  - Drift can cause inconsistent cross-locale emoji discoverability.
- **Study notes**: Compare missing entries against `3610` locales if coverage parity matters.

### `ky.dict`
- **Purpose**: Kyrgyz emoji keyword dictionary.
- **Observed format/symbols**:
  - Same binary wrapper and length-prefixed record structure.
  - Entry count: `3609`; decompressed size/header match: `356368`.
- **Dependencies**: zlib/UTF-8/little-endian parser.
- **Integration role**: Kyrgyz keyword mapping for emoji lookup.
- **Risks**:
  - Entry-count skew (`3609`) vs `3610` locales can produce subtle locale-specific omissions.
  - Any mismatch between header size and actual decompressed size should be treated as corruption.
- **Study notes**: Good candidate for “near-complete but not full” locale-diff analysis against baseline locales.

