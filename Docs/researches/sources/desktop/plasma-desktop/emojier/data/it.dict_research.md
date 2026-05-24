# Research: sources/desktop/plasma-desktop/emojier/data/it.dict

Source group: `group-011833-f4113a1e61a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/emojier/data/is.dict`
- **Purpose:** Icelandic emoji annotation dictionary for Plasma Emojier (`is` locale), generated from Unicode CLDR + `emoji-test.txt`.
- **Important symbols/config:** Binary starts with `00 06 ac 33 78 9c`; this matches Qt `qCompress` output (`78 9c` zlib stream after 4-byte length header). Loader expects Qt `QDataStream::Qt_5_15`, little-endian payload after `qUncompress`.
- **Dependencies:** Produced by `data/update-emoji-data.py`; consumed by `EmojiDict::load()` and locale resolution in `EmojiModel` (`emojierplugin.cpp`) via `QStandardPaths`.
- **Integration role:** Used when locale maps to `plasma/emoji/is.dict`; merged with fallback chain (`language/script truncation`, then mandatory `en.dict`), loaded in reverse so English ordering is preserved while localized text overwrites.
- **Risks:** Corrupt/incompatible binary silently degrades (no explicit validation/warnings on bad decompression/schema), partial locale coverage relies on English fallback, tone-variant consistency checks can collapse specialized tone handling if variant sets are incomplete.
- **Study notes:** File size is `66,673` bytes; on-disk bytes are compressed/non-text, so semantics come from generator/loader code, not direct manual reading.

### `sources/desktop/plasma-desktop/emojier/data/it.dict`
- **Purpose:** Italian emoji annotation dictionary (`it` locale) for localized names/keywords in Emojier search/display.
- **Important symbols/config:** Header `00 09 cd 4c 78 9c` indicates same Qt-compressed container + zlib stream; internal record schema is generated as: emoji UTF-8, description UTF-8, category `int32`, annotation list.
- **Dependencies:** Same generation pipeline (`update-emoji-data.py`, CLDR annotations + annotationsDerived); runtime decoding via `QDataStream` operator for `Emoji`.
- **Integration role:** Selected by BCP47 locale mapping (`it`), merged into shared emoji model with duplicate-key overwrite behavior (localized description/annotations can replace fallback while preserving previous fallbackDescription).
- **Risks:** Locale dictionary may not be complete; model correctness depends on matching category IDs from generated `emojicategory.cpp`; malformed data may just yield reduced/empty emoji set without hard failure.
- **Study notes:** Largest of the three here (`90,905` bytes), suggesting broader localized annotation payload than `is`/`ja`.

### `sources/desktop/plasma-desktop/emojier/data/ja.dict`
- **Purpose:** Japanese emoji annotation dictionary (`ja` locale) used by Plasma Emojier for Japanese descriptions/keywords.
- **Important symbols/config:** Header `00 07 f5 30 78 9c` follows same qCompress+zlib pattern; runtime parser infers skin-tone class from Unicode modifiers in emoji content (not stored as explicit tone enum in file).
- **Dependencies:** Generated from CLDR XML + Unicode emoji-test grouping; consumed with `EmojiDict::load()` merge logic and category-name mapping from generated category table.
- **Integration role:** Loaded for Japanese locale before/with fallback dictionaries, enabling Japanese search terms while preserving complete base coverage from `en.dict`.
- **Risks:** Same binary-compatibility coupling to Qt stream version/endianness; fallback can mask missing Japanese entries; two-tone/skin-tone mismatch triggers warning paths that flatten variant behavior.
- **Study notes:** Size is `73,976` bytes; despite being binary, behavior is well-defined by the checked-in generator and loader contracts.

