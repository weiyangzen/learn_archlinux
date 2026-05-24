# Research: sources/input/fcitx5/src/modules/emoji/data/sr_Latn_BA.dict

Source group: `group-022613-b93869bd4a46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [`sr_Cyrl_BA.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/sr_Cyrl_BA.dict)
- **Purpose:** Serbian (Cyrillic, Bosnia and Herzegovina) emoji annotation dictionary used by the Fcitx5 Emoji module.
- **Important format/symbols:** Binary container = `u32 expected_uncompressed_size` + zlib payload. Decompressed payload layout is `u32 nEmoji`, then repeated `emoji_utf8`, `u32 nAnnotations`, `annotation_utf8...` (little-endian lengths).
- **Observed data shape:** 1,496 emoji; 5,899 annotations; avg 3.94 annotations/emoji; max 9.
- **Dependencies:** Runtime parser in [`emoji.cpp`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/emoji.cpp); produced by [`update-emoji-data.py`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/update-emoji-data.py) from Unicode emoji-test + CLDR annotations.
- **Integration role:** Loaded when language key resolves to `sr_Cyrl_BA`; installed via data CMake glob.
- **Risks:** No per-key fallback if file exists, so quality/completeness is entirely this file’s coverage.
- **Study notes:** Header bytes follow the expected pattern (`78 9c` zlib after 4-byte size), parse is structurally clean (`trailing=0`).

### FILE 2: [`sr_Latn.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/sr_Latn.dict)
- **Purpose:** Serbian Latin emoji dictionary (general locale variant).
- **Important format/symbols:** Same serialized format as above; loader enforces UTF-8 validity.
- **Observed data shape:** 3,610 emoji; 14,657 annotations; avg 4.06; max 10.
- **Dependencies:** Same loader/generator chain; no special filter entry for `sr_Latn` in `filterMap`.
- **Integration role:** Primary Serbian Latin source; broader than `sr_Latn_BA`.
- **Risks:** Locale selection logic uses exact language string except specific zh remaps; mismatched locale tag can miss this file and trigger English fallback.
- **Study notes:** Much denser than `sr_Cyrl_BA`/`sr_Latn_BA`, likely full CLDR coverage.

### FILE 3: [`sr_Latn_BA.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/sr_Latn_BA.dict)
- **Purpose:** Serbian Latin (Bosnia and Herzegovina) localized annotations.
- **Important format/symbols:** Same zlib + length-prefixed UTF-8 schema.
- **Observed data shape:** 1,496 emoji; 5,826 annotations; avg 3.89; max 9.
- **Dependencies:** Same parser path.
- **Integration role:** Region-specific alternative to `sr_Latn.dict`.
- **Risks:** Much smaller vocabulary/coverage than `sr_Latn.dict`; if locale is `sr_Latn_BA`, users get this reduced set, not merged with `sr_Latn`.
- **Study notes:** Structurally valid; no parse slack (`trailing=0`).

### FILE 4: [`sv.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/sv.dict)
- **Purpose:** Swedish emoji annotation dictionary.
- **Important format/symbols:** Standard dict binary format; runtime `filterMap` includes `sv -> noSpace`.
- **Observed data shape:** 3,610 emoji; 14,887 annotations; avg 4.12; max 9.
- **Dependencies:** `noSpace` filter in loader strips annotations containing whitespace before indexing.
- **Integration role:** Swedish lookup source for `query` and `prefix`.
- **Risks:** Filtering can reduce discoverability for multi-word terms (intentional tradeoff to avoid over-broad matches).
- **Study notes:** Full-size locale file and parses cleanly.

### FILE 5: [`sw.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/sw.dict)
- **Purpose:** Swahili emoji annotation dictionary (generic `sw` locale).
- **Important format/symbols:** Same schema; no `sw`-specific filter in `filterMap`.
- **Observed data shape:** 3,610 emoji; 15,238 annotations; avg 4.22; max 9.
- **Dependencies:** Standard loader/generator.
- **Integration role:** Main Swahili dataset when language is `sw`.
- **Risks:** None specific beyond generic dict parse/corruption risk handled by fail-fast return.
- **Study notes:** Highest annotation density among this group.

### FILE 6: [`sw_KE.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/sw_KE.dict)
- **Purpose:** Swahili (Kenya) regional dictionary.
- **Important format/symbols:** Same schema despite `file(1)` mislabeling it as COM due to leading bytes.
- **Observed data shape:** 99 emoji; 185 annotations; avg 1.87; max 7.
- **Dependencies:** Same parser path.
- **Integration role:** Used when locale is exactly `sw_KE`.
- **Risks:** Very sparse coverage; because file exists, module will not fallback to `sw` or `en` automatically for missing keys.
- **Study notes:** Valid zlib payload and fully parseable; sparsity appears data-source driven, not corruption.

### FILE 7: [`ta.dict`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/emoji/data/ta.dict)
- **Purpose:** Tamil emoji annotation dictionary.
- **Important format/symbols:** Standard dict format, UTF-8 strings.
- **Observed data shape:** 3,610 emoji; 15,177 annotations; avg 4.20; max 9.
- **Dependencies:** Standard parser path; no Tamil-specific filter in loader.
- **Integration role:** Tamil lookup source in Emoji addon.
- **Risks:** Large payload (largest uncompressed in this set: 528,267 bytes) increases parse work at first load, though cached in `langToEmojiMap_`.
- **Study notes:** Structurally clean and comprehensive-size locale file.

