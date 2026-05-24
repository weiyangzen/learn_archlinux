# Research: sources/input/fcitx5/src/modules/emoji/data/th.dict

Source group: `group-022614-abd55be48c32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [te.dict](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/te.dict)
- **Purpose**: Telugu emoji annotation dictionary consumed by the emoji module at runtime.
- **Important structure/config**: Starts with 4-byte little-endian uncompressed size (`0x00000E1A`), then zlib stream (`0x78 0x9c`). Decompressed payload follows module format: `uint32 nEmoji`, then repeated `(emoji UTF-8 string, uint32 nAnnotations, annotation strings)`.
- **Dependencies/integration role**: Loaded by `EmojiParser::load()` in `emoji.cpp` via `zlib::uncompress`, `readInt32`, `readString`, and UTF-8 validation of emoji tokens.
- **Risks**: Binary asset is opaque in diffs/reviews; corruption causes load failure/fallback behavior. Annotation quality depends on generator inputs (Unicode/CLDR versions in `update-emoji-data.py`).
- **Study notes**: Compressed size `56,752` bytes; decompresses to `614,739` bytes. Leading content clearly includes Telugu labels (for 😀 etc.), confirming locale payload, not code.

### FILE: [tg.dict](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/tg.dict)
- **Purpose**: Tajik (`tg`) emoji annotation dictionary.
- **Important structure/config**: Same header+zlib pattern (`vN 05 00` length prefix, then `78 9c` stream) and same internal tuple layout.
- **Dependencies/integration role**: Same `emoji.cpp` parser path; annotations become keys in `EmojiMap` for exact/prefix query APIs.
- **Risks**: Any malformed length/string section triggers parser exception and dictionary rejection. Locale fallback may hide bad data unless tested directly.
- **Study notes**: Compressed `40,466`; decompressed `347,766`. Decompressed sample includes Cyrillic Tajik text for emoji names/keywords.

### FILE: [th.dict](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/th.dict)
- **Purpose**: Thai (`th`) emoji annotation dictionary.
- **Important structure/config**: 4-byte expected-size prefix (`0x0000074A`), then zlib payload; same record schema as above.
- **Dependencies/integration role**: Used by `Emoji::query`/`Emoji::prefix` after `loadEmoji("th", ...)`.
- **Risks**: Large binary data increases maintenance friction; keyword filtering behavior in `emoji.cpp` is language-dependent and can affect recall.
- **Study notes**: Compressed `49,710`; decompressed `477,924`. Leading strings are Thai descriptors (e.g., grin/smile terms), matching intended locale.

### FILE: [ti.dict](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/ti.dict)
- **Purpose**: Tigrinya (`ti`) emoji annotation dictionary.
- **Important structure/config**: Same format; smallest file in this batch, still valid zlib-wrapped dictionary.
- **Dependencies/integration role**: Parsed identically; no special per-language filter entry for `ti` in current `filterMap`, so all annotations from file are considered.
- **Risks**: Smaller dataset suggests lower coverage; user-visible search quality may be weaker versus larger locales.
- **Study notes**: Compressed `10,999`; decompressed `46,273`. Decompressed sample shows Ge’ez-script labels and keywords.

### FILE: [tk.dict](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/tk.dict)
- **Purpose**: Turkmen (`tk`) emoji annotation dictionary.
- **Important structure/config**: Same binary envelope and parser contract; strings are UTF-8.
- **Dependencies/integration role**: Loaded from `emoji/data/tk.dict` via `StandardPaths::PkgData`; contributes to in-memory `langToEmojiMap_` cache.
- **Risks**: If dictionary is missing/corrupt, module falls back to English when enabled, potentially masking localization regressions.
- **Study notes**: Compressed `46,644`; decompressed `290,221`. Decompressed sample includes Turkmen Latin text (`syrtarma`, `ýüz`, etc.).

### FILE: [to.dict](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/to.dict)
- **Purpose**: Tongan (`to`) emoji annotation dictionary.
- **Important structure/config**: Same `len-prefix + zlib + (emoji, annotations)` layout.
- **Dependencies/integration role**: Same emoji module loading/query path; data is generated (not hand-edited) by `data/update-emoji-data.py`.
- **Risks**: Generated-data drift risk: script pins `EMOJI_VERSION=14.0`, `CLDR_VERSION=41.0`; if repo/runtime expects newer emoji sets, this file can lag.
- **Study notes**: Compressed `29,757`; decompressed `190,337`. Decompressed sample shows Tongan phrases (`mata fiefia...`), confirming locale alignment.

