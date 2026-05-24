# Research: sources/desktop/plasma-desktop/emojier/data/kn.dict

Source group: `group-011836-5abf0f246bb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/emojier/data/kn.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/kn.dict)
- **Purpose**: Kannada (`kn`) emoji dictionary payload for Plasma `emojier`; stores emoji display labels plus search keywords/synonyms in Kannada.
- **Observed format**:
  - File size: `117,451` bytes (compressed binary).
  - Bytes `4..` start with zlib header `78 9c`; first 4 bytes are a non-zlib prefix (`00 13 a5 b1`), likely version/checksum/metadata.
  - Decompressed size: `1,287,601` bytes.
  - Binary schema (little-endian), fully validated end-to-end:
    - `u32 entry_count` (`3779`)
    - repeated per entry:
      - `u32 emoji_len` + UTF-8 emoji bytes
      - `u32 name_len` + UTF-8 localized name
      - `u32 field_x` (seen values: `1,2,4,5,6,7,8,9,10`; semantics unknown)
      - `u32 keyword_count`
      - repeated keywords: `u32 kw_len` + UTF-8 keyword bytes
- **Important symbols/configuration**:
  - Locale binding is filename-based: `kn.dict`.
  - First entry: `😀` / `ಹಾಸ್ಯದ ಮುಖ`.
  - Last entry: Wales flag tag-sequence / `ಧ್ವಜ: ವೇಲ್ಸ್‌`.
  - Max observed per-entry keyword count: `20`; max name length: `207` bytes.
- **Dependencies**:
  - Consumer must support zlib inflate from offset `4`.
  - UTF-8 decoding for Kannada text.
  - Strict little-endian parser matching the exact field order above.
- **Integration role**:
  - Feeds locale-aware emoji search/autocomplete in Plasma desktop emojier.
- **Risks**:
  - Opaque binary: manual edits are unsafe; corruption likely if structure is not preserved.
  - Unknown `field_x` meaning: changing/rebuilding without generator knowledge can break ranking/filter behavior.
  - Parser fragility if code assumes plain text `.dict` instead of this packed structure.
- **Study notes**:
  - Treat this as generated artifact; locate generator script/source format before modifying.
  - Add schema docs/tests in codebase parser to lock format assumptions (offset, endian, `field_x`, keyword loop).

### [sources/desktop/plasma-desktop/emojier/data/ko.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/ko.dict)
- **Purpose**: Korean (`ko`) emoji dictionary payload for Plasma `emojier`; stores Korean emoji names and keyword aliases for lookup.
- **Observed format**:
  - File size: `84,034` bytes (compressed binary).
  - Same layout pattern as `kn.dict`: 4-byte prefix (`00 08 ca a4`) then zlib stream (`78 9c`).
  - Decompressed size: `576,164` bytes.
  - Same validated schema:
    - `u32 entry_count` (`3779`)
    - per entry: emoji bytes, localized name, `field_x`, keyword count, keyword list.
- **Important symbols/configuration**:
  - Locale binding is filename-based: `ko.dict`.
  - First entry: `😀` / `활짝 웃는 얼굴`.
  - Last entry: Wales flag tag-sequence / `깃발: 웨일즈`.
  - `field_x` value set matches `kn.dict` (`1,2,4,5,6,7,8,9,10`).
  - Max observed per-entry keyword count: `22`; max name length: `81` bytes.
- **Dependencies**:
  - zlib decompression from byte offset `4`.
  - UTF-8 decoding for Korean strings.
  - Same binary parser contract as other locale dictionaries.
- **Integration role**:
  - Korean-language search index for emoji picker behavior (query matching/synonym hits).
- **Risks**:
  - Binary artifact risk identical to `kn.dict` (easy to corrupt, hard to diff-review meaningfully).
  - If locale files drift in schema/version from parser expectations, runtime failures or silent bad matches can occur.
- **Study notes**:
  - Keep locale dicts schema-consistent across languages.
  - If regeneration is needed, verify deterministic output and locale completeness (same `3779` entry coverage).

