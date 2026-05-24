# Research: sources/desktop/plasma-desktop/emojier/data/sat.dict

Source group: `group-011846-ec8fe6c404e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/emojier/data/ro.dict`

- **Purpose**
  - Romanian locale emoji dictionary consumed by Plasma Emojier for localized emoji descriptions/annotations.
  - Binary payload generated from CLDR annotations + `emoji-test.txt`, then compressed with Qt `qCompress`.

- **Important symbols / format**
  - Stored under `plasma/emoji/<locale>.dict` install path (`data/CMakeLists.txt`).
  - Serialization contract comes from `update-emoji-data.py` + `emojidict.h`/`emojidict.cpp`:
    - `qCompress(QDataStream)` buffer
    - stream version `Qt_5_15`, little-endian
    - leading `UInt32` emoji entry count, then per-entry UTF-8 emoji, UTF-8 description, `Int32` category, `QList<QByteArray>` annotations.
  - Measured facts: compressed `89244` bytes, decompressed `649925` bytes, `3779` entries.

- **Dependencies**
  - Runtime: Qt `qUncompress`, `QDataStream`, `EmojiDict::load`.
  - Build-time generation: Unicode emoji test data + CLDR zip via `update-emoji-data.py`.
  - Fallback behavior in `EmojiModel`: locale-specific dict merges with generic locale and `en.dict`.

- **Integration role**
  - Loaded when locale resolves to `ro` (or via fallback chain).
  - Merged in reverse-priority load sequence so English ordering is preserved while localized text overrides where available.

- **Risks**
  - Binary format coupling: any stream-layout/version mismatch breaks loading silently or corrupts parsed entries.
  - Data freshness risk: fixed generator versions (`EMOJI_VERSION`, `CLDR_VERSION`) can lag upstream Unicode/CLDR.
  - Coverage mismatch risk: if localized entries drop, fallback to English happens but quality degrades.

- **Study notes**
  - Treat as generated artifact; do not hand-edit.
  - Verify regeneration with the script and keep Qt stream settings unchanged unless reader/writer are updated together.
  - Good reference file for “full-ish locale coverage” (same entry count as `ru` here).

---

## FILE: `sources/desktop/plasma-desktop/emojier/data/ru.dict`

- **Purpose**
  - Russian locale emoji annotation dictionary for Emojier search/tooltips/categories.

- **Important symbols / format**
  - Same binary schema as above (`qCompress` + `QDataStream Qt_5_15 LE` + entry list).
  - Measured facts: compressed `91994` bytes, decompressed `783719` bytes, `3779` entries.

- **Dependencies**
  - Same loader/generator stack (`EmojiDict::load`, `update-emoji-data.py`, CLDR + Unicode source data).

- **Integration role**
  - Selected for `ru` locale path resolution; merged with fallback dictionaries and `en.dict` for missing labels/order stability.

- **Risks**
  - Parsing/compatibility risk identical to `ro.dict`.
  - Large localized text payload increases artifact size; still acceptable but relevant for packaging footprint.
  - If CLDR annotation semantics change, parser assumptions (`annotation` nodes, `type="tts"`) can miss data.

- **Study notes**
  - Useful comparison baseline with `ro.dict`: equal emoji coverage count (`3779`) but larger decompressed text body.
  - Any changes should be validated by loading model and checking category/search behavior, not just file presence.

---

## FILE: `sources/desktop/plasma-desktop/emojier/data/rw.dict`

- **Purpose**
  - Kinyarwanda locale emoji dictionary.

- **Important symbols / format**
  - Same generated binary format and stream contract.
  - Measured facts: compressed `49418` bytes, decompressed `389367` bytes, `2649` entries.

- **Dependencies**
  - Same runtime/build-time dependencies as other `.dict` files.

- **Integration role**
  - Provides localized labels where available; unresolved entries rely on fallback dictionaries (eventually `en.dict`).

- **Risks**
  - Lower entry count than `ro/ru` means heavier fallback usage, affecting localization completeness.
  - Same binary compatibility and upstream-data drift risks.

- **Study notes**
  - Coverage differences are expected by locale due to CLDR annotation availability.
  - When auditing localization quality, compare entry counts and missing-description rate across locales.

---

## FILE: `sources/desktop/plasma-desktop/emojier/data/sat.dict`

- **Purpose**
  - Santali locale emoji dictionary with relatively limited annotation coverage.

- **Important symbols / format**
  - Same schema/serialization contract.
  - Measured facts: compressed `8142` bytes, decompressed `44905` bytes, `572` entries.

- **Dependencies**
  - Same generator and loader pipeline.

- **Integration role**
  - Acts as a sparse locale overlay; most emoji metadata will come from fallback dictionaries.

- **Risks**
  - Very low coverage increases dependency on fallback language, potentially mixed-language UX.
  - Any malformed generation is harder to notice because file is small and still “loads.”

- **Study notes**
  - This file is a good edge case for testing fallback correctness and search behavior with partial localization.
  - Regression checks should include: dict load success, no model crashes, and sensible fallback descriptions/annotations.

