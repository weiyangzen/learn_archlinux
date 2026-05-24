# Research: sources/desktop/plasma-desktop/emojier/data/lij.dict

Source group: `group-011837-b4f71b2da982`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/emojier/data/kok.dict`
- **Purpose:** Locale-specific emoji annotation dictionary for locale code `kok`.
- **Important symbols/configuration:** Binary `qCompress` payload; decompresses to `867,756` bytes with `3,776` emoji entries. Wire format matches `EmojiDict::load()` expectations (`QDataStream`, `Qt_5_15`, little-endian).
- **Dependencies:** Produced by `update-emoji-data.py` from Unicode `emoji-test.txt` + CLDR annotations/annotationsDerived; loaded by [`emojidict.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp) and selected by [`emojierplugin.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp).
- **Integration role:** Used when locale resolution picks `plasma/emoji/kok.dict`; merged with fallback dictionaries (generic + `en.dict`) in reverse load order.
- **Risks:** Binary blob is not review-friendly; corruption or schema drift would fail at runtime parse. Locale completeness still depends on CLDR coverage/version.
- **Study notes:** Near-full entry count, so likely high localization coverage compared with sparse locale dicts.

## FILE: `sources/desktop/plasma-desktop/emojier/data/ku.dict`
- **Purpose:** Locale dictionary for locale code `ku`.
- **Important symbols/configuration:** Decompresses to `14,278` bytes with `310` entries (compressed `3,767` bytes), same stream format as above.
- **Dependencies:** Same generation/consumption pipeline as other `.dict` files (`update-emoji-data.py` → `EmojiDict::load()`).
- **Integration role:** Locale-specific overlay; English fallback still always loaded.
- **Risks:** Very low entry count means localized descriptions/keywords are sparse; search relevance and localized tooltip coverage will rely heavily on fallback `en.dict`.
- **Study notes:** This file is structurally valid but intentionally/necessarily minimal for this locale dataset.

## FILE: `sources/desktop/plasma-desktop/emojier/data/ky.dict`
- **Purpose:** Locale dictionary for locale code `ky`.
- **Important symbols/configuration:** Decompresses to `565,917` bytes with `3,779` entries (compressed `69,004` bytes), same Qt stream format.
- **Dependencies:** Generated from CLDR + Unicode emoji data; consumed by `EmojiDict` merge logic.
- **Integration role:** Primary locale annotation source when BCP47 resolution maps to `ky.dict`, then merged with broader fallback chain.
- **Risks:** Same binary-maintenance risks; if CLDR entries lag Unicode versioning, some descriptions can be fallback-only.
- **Study notes:** Entry count is near `kok`, indicating broad locale coverage.

## FILE: `sources/desktop/plasma-desktop/emojier/data/lb.dict`
- **Purpose:** Locale dictionary for locale code `lb`.
- **Important symbols/configuration:** Recognized as Qt compressed dictionary (`TTComp archive` style by `file`), decompresses to `320,738` bytes with `2,649` entries.
- **Dependencies:** Built by script constants (`EMOJI_VERSION=16.0`, `CLDR_VERSION=46.0`) and installed via [`data/CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/CMakeLists.txt).
- **Integration role:** Mid-density locale overlay; complements `en.dict` rather than fully replacing it.
- **Risks:** Partial coverage can create mixed-language UX (localized + English fallback descriptions).
- **Study notes:** Substantially larger than `ku`, smaller than near-full dicts (`kok`, `ky`), so mixed completeness is expected.

## FILE: `sources/desktop/plasma-desktop/emojier/data/lij.dict`
- **Purpose:** Locale dictionary for locale code `lij`.
- **Important symbols/configuration:** Decompresses to `221,510` bytes with `2,671` entries (compressed `34,801` bytes), same serialized `Emoji` entry schema.
- **Dependencies:** Same Unicode/CLDR extraction path and Qt serialization contract as peers.
- **Integration role:** Locale-specific annotations for `lij`, merged into model before UI use.
- **Risks:** Partial dataset; fallback behavior is critical for missing entries. Binary-only diffs hinder code review and blame granularity.
- **Study notes:** Similar density to `lb`, suggesting moderate localization breadth rather than full parity with English baseline.

