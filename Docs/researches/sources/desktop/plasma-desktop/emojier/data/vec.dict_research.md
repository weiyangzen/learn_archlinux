# Research: sources/desktop/plasma-desktop/emojier/data/vec.dict

Source group: `group-011855-8ae625d94fe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/emojier/data/uz.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/uz.dict)
- **Purpose:** Uzbek localization dictionary for Emojier search/labels.
- **Important format/symbols:** Qt-compressed binary blob (`qCompress` layout): 4-byte uncompressed-size prefix, then zlib payload of a `QDataStream` list of emoji records. Parsed cleanly as **3779 entries** (category range `1..10`, avg annotations `5.71`).
- **Dependencies/integration:** Consumed by `EmojiDict::load` via `qUncompress` + `QDataStream(Qt_5_15, LittleEndian)`. Loaded through locale lookup `plasma/emoji/<locale>.dict`, then merged with fallback English data in reverse-load order.
- **Risks:** Binary-format coupling to reader/generator; corruption or stream-version drift can break load. Locale text quality is data-driven (CLDR quality).
- **Study notes:** This file looks like a near-complete locale set (same entry count as `vi.dict`), so Uzbek users should get broad localized search coverage.

### [sources/desktop/plasma-desktop/emojier/data/vec.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/vec.dict)
- **Purpose:** Venetian (`vec`) localization overrides.
- **Important format/symbols:** Same binary format, but only **2 entries** parsed (`🍇`, `🍈`, category `5`), avg annotations `3.0`.
- **Dependencies/integration:** Merged over English fallback; only matching emoji records are replaced, preserving English fallback description internally.
- **Risks:** Extremely sparse locale coverage; almost all search terms/descriptions will still come from `en.dict`.
- **Study notes:** This is effectively a patch dictionary, not a full translation set.

### [sources/desktop/plasma-desktop/emojier/data/vi.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/vi.dict)
- **Purpose:** Vietnamese localization dictionary.
- **Important format/symbols:** Same Qt binary structure; **3779 entries** parsed, category range `1..10`, avg annotations `5.01`.
- **Dependencies/integration:** Loaded by the same `EmojiDict::load` path and merged with fallback chain.
- **Risks:** Same binary compatibility risk; any missing local terms depend on fallback behavior.
- **Study notes:** Appears full-size and production-grade for localized search/tooltip descriptions.

### [sources/desktop/plasma-desktop/emojier/data/wo.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/wo.dict)
- **Purpose:** Wolof localization dictionary.
- **Important format/symbols:** Same structure; **2696 entries** parsed (partial vs full sets), category range `1..10`, avg annotations `4.4`, with some entries having zero annotations.
- **Dependencies/integration:** Locale dictionary overlays English during merge.
- **Risks:** Partial corpus can reduce local-language discoverability for many emoji; quality depends on fallback and term completeness.
- **Study notes:** Mid-coverage locale: better than patch-level, but not full parity with large locales.

### [sources/desktop/plasma-desktop/emojier/data/xh.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/xh.dict)
- **Purpose:** Xhosa localization dictionary.
- **Important format/symbols:** Same structure; **2649 entries** parsed (partial), category range `1..10`, avg annotations `4.49`.
- **Dependencies/integration:** Same locale resolution + merge pipeline.
- **Risks:** Partial translation set means mixed localized/fallback UX and weaker localized search in uncovered emoji.
- **Study notes:** Similar profile to `wo.dict`: usable but incomplete locale coverage.

### Cross-file integration notes
- **Generator dependency:** These `.dict` files are generated from Unicode emoji data + CLDR annotation XML by `update-emoji-data.py`; writer uses `QDataStream(Qt_5_15, LittleEndian)` + `qCompress`.
- **Runtime dependency:** Reader in Emojier expects that exact stream shape and merges locale files over `en.dict`.
- **Primary operational risk:** Any format/schema change in generator or Qt stream expectations can invalidate all locale dictionaries at runtime.

