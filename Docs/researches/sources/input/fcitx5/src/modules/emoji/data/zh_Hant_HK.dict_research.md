# Research: sources/input/fcitx5/src/modules/emoji/data/zh_Hant_HK.dict

Source group: `group-022617-3a8268490c31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `yue_Hans.dict`
- **Purpose**: Prebuilt Cantonese (Simplified script) emoji annotation dictionary for Fcitx5 emoji lookup.
- **Format / symbols**: Binary container: 4-byte little-endian uncompressed size, then zlib payload (`0x78 0x9c`). Payload schema is `u32 nEmoji`, then repeated `(emoji_utf8, u32 nAnnotations, annotation_utf8...)`.
- **Observed data**: `compressed=41,229`, `uncompressed=242,174`, `n_emoji=3,610`, `total_annotations=14,991`, parse clean (`trailing_bytes=0`).
- **Dependencies**: Produced by `data/update-emoji-data.py` from Unicode emoji-test + CLDR annotations; consumed by `emoji.cpp` via zlib `uncompress`.
- **Integration role**: Loaded by language key matching CLDR-style tags. If missing/corrupt, module falls back to English (if enabled).
- **Risks**: Opaque binary blob (hard to diff/review), version drift with generator inputs (emoji/cldr versions), runtime failure if header size or zlib payload is corrupt.
- **Study notes**: Not hand-editable; regenerate via script. Useful checks: size header matches decompressed length, full payload parse, UTF-8 validation of emoji strings.

### `zh.dict`
- **Purpose**: Simplified Chinese emoji annotation dictionary (used for `zh` and mapped `zh_CN`).
- **Format / symbols**: Same packed schema as above; generated artifacts, not source text.
- **Observed data**: `compressed=42,870`, `uncompressed=251,604`, `n_emoji=3,610`, `total_annotations=15,163`, `trailing_bytes=0`.
- **Dependencies**: Loader applies Chinese-specific annotation filter in `emoji.cpp` (`utf8::lengthValidated(str) > 2`) to reduce noisy short matches.
- **Integration role**: Key path for Chinese input users; also fallback base for some mapped locales.
- **Risks**: Filter heuristic may hide useful short annotations; dictionary updates tied to CLDR/emoji versions in generator script.
- **Study notes**: Compare against `zh_Hant*` to understand coverage/annotation differences; this file has the highest annotation count among the listed Chinese variants.

### `zh_Hant.dict`
- **Purpose**: Traditional Chinese emoji annotation dictionary (mapped from `zh_TW`).
- **Format / symbols**: Same zlib-packed binary dictionary schema.
- **Observed data**: `compressed=36,276`, `uncompressed=203,676`, `n_emoji=3,610`, `total_annotations=11,699`, `trailing_bytes=0`.
- **Dependencies**: Same generator/loader pipeline; same Chinese length filter in runtime.
- **Integration role**: Locale-specific annotation surface for Traditional Chinese users, with full emoji count but fewer annotations than `zh`.
- **Risks**: Annotation sparsity relative to `zh` may reduce recall in keyword search; binary artifact is hard to audit directly.
- **Study notes**: Good candidate to inspect CLDR annotation completeness for locale quality tuning.

### `zh_Hant_HK.dict`
- **Purpose**: Hong Kong Traditional Chinese emoji annotation dictionary (mapped from `zh_HK`).
- **Format / symbols**: Same binary/zlib schema (despite `file(1)` mislabeling it as OpenPGP due magic-byte coincidence).
- **Observed data**: `compressed=26,568`, `uncompressed=175,768`, `n_emoji=2,261`, `total_annotations=9,151`, `trailing_bytes=0`.
- **Dependencies**: Explicitly targeted by `languageMap` in `emoji.cpp` (`zh_HK -> zh_Hant_HK`) plus Chinese filter.
- **Integration role**: HK-specific lookup dictionary; materially smaller emoji coverage than `zh`/`zh_Hant`.
- **Risks**: Coverage gap (`2,261` vs `3,610`) can cause missing locale results and more fallback-to-English behavior.
- **Study notes**: Highest-priority Chinese locale file to monitor for upstream CLDR coverage improvements.

### `zu.dict`
- **Purpose**: Zulu emoji annotation dictionary for locale-aware keyword-to-emoji lookup.
- **Format / symbols**: Same 4-byte size header + zlib payload schema.
- **Observed data**: `compressed=45,261`, `uncompressed=282,689`, `n_emoji=3,524`, `total_annotations=14,775`, `trailing_bytes=0`.
- **Dependencies**: Same Unicode/CLDR generation flow and runtime parser.
- **Integration role**: Provides non-English fallback quality for `zu` users; near-full emoji coverage.
- **Risks**: Locale availability depends on CLDR annotation presence (`filtered_emojis` logic can reduce entries); any parse failure reverts to English behavior.
- **Study notes**: Strong coverage but still below 3,610; inspect missing set if locale completeness is a goal.

