# Research: sources/input/fcitx5/src/modules/emoji/data/he.dict

Source group: `group-022601-be34f61c7079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/gd.dict`
- **Purpose**: Scottish Gaelic emoji keyword dictionary for Fcitx5 emoji lookup.
- **Format/signals**: 4-byte little-endian uncompressed-size prefix (`372149`), then zlib stream (`0x78 0x9c`). Decompresses to `372149` bytes, `3610` emoji entries.
- **Important structure**: `u32 nEmoji`, then repeated `string emoji`, `u32 nAnnotations`, repeated `string annotation` (UTF-8).
- **Content sample**: 😀 annotations include `aodann`, `aodann le gàire`, `fiamh-ghàire`.
- **Dependencies/integration**: Loaded by `EmojiParser::load()` in `emoji.cpp` (zlib `uncompress`, UTF-8 validation), accessed via `Emoji::query/prefix/check`.
- **Risks**:
  - Binary-only asset; manual edits are unsafe.
  - Any schema drift breaks load with “Failed to load emoji dictionary”.
  - Annotation filtering in runtime may drop broad tokens.
- **Study notes**: Generated (not hand-authored) by `data/update-emoji-data.py` from Unicode emoji-test + CLDR annotations.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/gl.dict`
- **Purpose**: Galician emoji keyword dictionary.
- **Format/signals**: Prefix size `289076`, zlib payload; decompresses successfully, `3610` entries.
- **Important structure**: Same packed schema as above (`u32/string` sequence).
- **Content sample**: 😀 annotations include `cara`, `cara moi riseira`, `sorriso`.
- **Dependencies/integration**: Same loader path in `emoji.cpp`; indexed into `EmojiMap` from annotations to emoji list.
- **Risks**:
  - Corruption or truncation causes parse/runtime errors.
  - Duplicate/very broad annotations are reduced by parser logic (keeps 1–2 emoji per token).
- **Study notes**: Installed via `data/CMakeLists.txt` into `.../emoji/data/`.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/gu.dict`
- **Purpose**: Gujarati emoji keyword dictionary.
- **Format/signals**: Prefix size `554369`, zlib payload; decompresses successfully, `3610` entries.
- **Important structure**: Same serialized schema; UTF-8 Gujarati text in annotations.
- **Content sample**: 😀 annotations include `ચહેરો`, `સ્મિત`, `સ્મિત કરતો ચહેરો`.
- **Dependencies/integration**: Same zlib + parser path; no locale-specific loader special-case beyond language code selection.
- **Risks**:
  - Low ASCII visibility can mislead quick inspection; always decode as UTF-8 after decompression.
  - Any malformed UTF-8 emoji field fails validation.
- **Study notes**: Good case for validating Unicode handling end-to-end in tooling/tests.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/ha.dict`
- **Purpose**: Hausa emoji keyword dictionary.
- **Format/signals**: Prefix size `286776`, zlib payload; decompresses successfully, `3302` entries (fewer than most others here).
- **Important structure**: Same binary schema.
- **Content sample**: 😀 annotations include `fuska`, `fuska mai murmushin baki har kunne`.
- **Dependencies/integration**: Same runtime parser; missing locale data can trigger fallback to English (`loadEmoji(..., fallbackToEn)`).
- **Risks**:
  - Entry-count variance vs other locales is expected from source CLDR coverage; don’t treat as corruption by itself.
  - Search quality depends on annotation completeness.
- **Study notes**: Compare with CLDR source coverage when auditing locale quality.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/he.dict`
- **Purpose**: Hebrew emoji keyword dictionary.
- **Format/signals**: Prefix size `376279`, zlib payload; decompresses successfully, `3610` entries.
- **Important structure**: Same `u32/string` serialized layout.
- **Content sample**: 😀 annotations include `חיוך`, `חיוך רחב`, `מחייך`, `פרצוף`.
- **Dependencies/integration**:
  - `emoji.cpp` applies `noSpace` filter for `he` in `filterMap` (space-containing annotations skipped at load).
  - Loaded from `emoji/data/he.dict` via `StandardPaths::PkgData`.
- **Risks**:
  - Locale-specific filtering can remove multi-word labels, changing recall behavior.
  - Any mismatch between generator and parser encoding assumptions breaks lookup.
- **Study notes**: Hebrew is explicitly listed in runtime filter policy; behavior may differ from unfiltered locales.

**Cross-file research notes**
- All five files are generated compressed dictionaries, not source text assets.
- Generator: `data/update-emoji-data.py` writes little-endian lengths + UTF-8 strings, then zlib-compresses and prepends uncompressed length.
- Loader: `emoji.cpp` depends on zlib (`ZLIB::ZLIB` in CMake), validates UTF-8 emoji strings, and builds annotation→emoji map with lightweight dedup limiting.

