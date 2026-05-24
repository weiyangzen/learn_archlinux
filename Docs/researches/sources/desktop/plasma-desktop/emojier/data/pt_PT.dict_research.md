# Research: sources/desktop/plasma-desktop/emojier/data/pt_PT.dict

Source group: `group-011845-c84624b57888`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/emojier/data/pt.dict`
- **Purpose**: Locale-specific emoji annotation dictionary for Portuguese (`pt`), consumed by Plasma’s emojier plugin at runtime.
- **Important symbols/config**: Binary starts with `00 08` then zlib stream (`78 9c`), matching generator output (`qCompress(QDataStream payload)` in `update-emoji-data.py`).
- **Dependencies**: Produced from Unicode `emoji-test.txt` + CLDR annotations/annotationsDerived by `update-emoji-data.py`; loaded by `EmojiDict::load()` via `emojierplugin.cpp`.
- **Integration role**: Installed by `data/CMakeLists.txt` into `${KDE_INSTALL_DATADIR}/plasma/emoji`; selected through locale fallback chain (`pt_* -> pt -> en`).
- **Risks**:
  - Opaque binary, hard to review in diffs.
  - Format coupled to Qt serialization/compression behavior and reader expectations.
  - Staleness risk if CLDR/Emoji version updates aren’t regenerated.
- **Study notes**: Largest of this batch (80,858 bytes), likely richer coverage. SHA-256: `6b6f7f...64497b`.

## FILE: `sources/desktop/plasma-desktop/emojier/data/pt_PT.dict`
- **Purpose**: Regional Portuguese (`pt_PT`) emoji annotation override/specialization.
- **Important symbols/config**: `file` recognizes “TTComp archive data, binary, 4K dictionary”; header also shows zlib stream after 4-byte prefix.
- **Dependencies**: Same generation pipeline as above; derived from CLDR locale XML pair.
- **Integration role**: Preferred when locale is `pt_PT`; if missing entries, plugin merges/falls back to `pt` then `en`.
- **Risks**:
  - Regional dictionary may be partial; behavior depends on merge order correctness.
  - Binary-only inspection makes linguistic regressions hard to catch manually.
- **Study notes**: 55,957 bytes. SHA-256: `a17a2c...ff24ff`.

## FILE: `sources/desktop/plasma-desktop/emojier/data/qu.dict`
- **Purpose**: Quechua (`qu`) emoji annotation dictionary.
- **Important symbols/config**: `file` reports “TTComp archive data, binary, 2K dictionary”; still zlib-compressed Qt stream format.
- **Dependencies**: Unicode+CLDR data availability for locale; generated only if filtered emoji set is non-empty.
- **Integration role**: Locale-specific annotations for `qu`; merged with `en.dict` for completeness.
- **Risks**:
  - Potential sparse coverage in upstream CLDR for minority-language locales.
  - If generator or reader format changes, silent load failures are possible unless runtime warns.
- **Study notes**: 56,229 bytes. SHA-256: `2d0299...599f75`.

## FILE: `sources/desktop/plasma-desktop/emojier/data/quc.dict`
- **Purpose**: K’iche’/Q’eqchi’-style locale tag (`quc`) emoji annotation dictionary.
- **Important symbols/config**: `file` reports “TTComp archive data, binary, 4K dictionary”; binary payload pattern consistent with other dicts.
- **Dependencies**: Same pipeline and Qt serialization assumptions.
- **Integration role**: Used when locale resolves to `quc`; plugin fallback still guarantees `en` baseline ordering.
- **Risks**:
  - Locale tag correctness matters; mismatches with runtime BCP47→underscore conversion can bypass this file.
  - Hard to spot semantic drift without regenerating from known CLDR snapshot.
- **Study notes**: 50,273 bytes. SHA-256: `5d13a9...438313`.

## FILE: `sources/desktop/plasma-desktop/emojier/data/rhg.dict`
- **Purpose**: Locale-specific dictionary for `rhg` (Rohingya language tag).
- **Important symbols/config**: Treated as generic “data” by `file`, but header still has `78 9c` compressed stream signature.
- **Dependencies**: Same generator/loader chain; may reflect limited CLDR coverage.
- **Integration role**: Optional locale layer before defaulting to `en`.
- **Risks**:
  - Smaller size suggests potentially limited annotation set.
  - Since `file` does not identify container subtype here, tooling consistency is weaker.
- **Study notes**: 16,901 bytes. SHA-256: `b28d02...53bcc`.

## FILE: `sources/desktop/plasma-desktop/emojier/data/rm.dict`
- **Purpose**: Romansh (`rm`) emoji dictionary.
- **Important symbols/config**: Very small binary (745 bytes) with compressed-stream signature.
- **Dependencies**: Generated only when at least one emoji has a `tts` description for locale; script skips empty locales.
- **Integration role**: Provides minimal locale annotations, with heavy reliance on `en.dict` fallback for full dataset.
- **Risks**:
  - Extremely small payload implies near-empty locale coverage; user-visible annotations likely mostly from fallback.
  - Regression risk if fallback order changes, because this file alone is insufficient.
- **Study notes**: Smallest file in set by far. SHA-256: `0e089b...e7dfd2`.

### Cross-file integration context (applies to all six)
- Runtime selection/merge logic is in `emojierplugin.cpp`:
  - Builds locale dict path `plasma/emoji/<bcp47_with_underscores>.dict`.
  - Adds progressively generic locale parents.
  - Always appends `plasma/emoji/en.dict`.
  - Loads in reverse order so `en` provides stable ordering and locale files override fields.
- Build/install path is in `data/CMakeLists.txt` (`file(GLOB "*.dict")` + install to `plasma/emoji`).
- Source of truth for regeneration is `data/update-emoji-data.py` (Qt `QDataStream` little-endian payload + `qCompress`).

