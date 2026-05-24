# Research: sources/desktop/plasma-desktop/emojier/data/ne.dict

Source group: `group-011841-e67a3b4531b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/emojier/data/mt.dict`
- **Purpose**: Locale emoji annotation dictionary for `plasma-emojier` (filename suggests `mt` locale, likely Maltese).
- **Important symbols/configuration**:
  - Generated artifact, not source text.
  - Produced by [`update-emoji-data.py`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/update-emoji-data.py) using `EMOJI_VERSION="16.0"` and `CLDR_VERSION="46.0"`.
  - Binary format: `qCompress(...)` over Qt `QDataStream` (`Qt_5_15`, little-endian), record fields are emoji UTF-8, description UTF-8, category `int32`, annotations list.
- **Dependencies**:
  - Runtime decode in [`emojidict.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp) and [`emojidict.h`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.h).
  - Installed by [`data/CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/CMakeLists.txt) to `share/plasma/emoji`.
- **Integration role**:
  - Selected via locale fallback chain in [`emojierplugin.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp): exact locale, then less specific locale, then `en.dict`.
  - Loaded in reverse order so English provides baseline ordering/completeness, locale file overlays localized labels/annotations.
- **Risks**:
  - Corrupt/truncated binary can silently yield empty/partial load (no strict stream-status validation here).
  - Incomplete tone/two-tone coverage triggers runtime warnings and fallback behavior.
- **Study notes**:
  - Treat as generated data; do not hand-edit.
  - Verify with generator script and Qt-based reader tooling, not plain-text inspection.

### FILE: `sources/desktop/plasma-desktop/emojier/data/my.dict`
- **Purpose**: Locale emoji annotation dictionary for `my` locale (likely Burmese/Myanmar).
- **Important symbols/configuration**:
  - Same generated binary contract as above (`qCompress` + Qt stream, fixed stream version/endianness).
  - Source data pipeline is Unicode emoji test data + CLDR annotations via [`update-emoji-data.py`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/update-emoji-data.py).
- **Dependencies**:
  - Parsed into `Emoji` objects by `operator>>` in [`emojidict.h`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.h), including automatic skin-tone classification from codepoints.
- **Integration role**:
  - Locale overlay layer in the model build path in [`emojierplugin.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp).
  - Helps localize search annotations and tooltip descriptions while preserving global emoji list structure.
- **Risks**:
  - If missing or unreadable, behavior degrades to fallback dictionaries (usually English baseline).
  - Format drift between generator and reader would break compatibility; currently mitigated by fixed `QDataStream::Qt_5_15`.
- **Study notes**:
  - Compare against `en.dict` behavior to understand what is locale-specific vs baseline.
  - Keep regeneration reproducible from pinned Unicode/CLDR versions.

### FILE: `sources/desktop/plasma-desktop/emojier/data/ne.dict`
- **Purpose**: Locale emoji annotation dictionary for `ne` locale (likely Nepali).
- **Important symbols/configuration**:
  - Installed as a data-only artifact; no code in this file.
  - Generated and compressed with the same Qt binary schema as other `.dict` files.
- **Dependencies**:
  - Consumed by `EmojiDict::load()` in [`emojidict.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp).
  - Category IDs resolve through generated category table in [`emojicategory.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojicategory.cpp).
- **Integration role**:
  - Locale-specific metadata layer in the dictionary merge sequence (`en` baseline + locale overrides).
  - Contributes localized descriptions/keywords used by UI/search, not executable logic.
- **Risks**:
  - Any malformed content may not hard-fail loudly; can cause subtle localization gaps.
  - Category/annotation mismatches across upstream Unicode/CLDR revisions can surface as UI inconsistencies.
- **Study notes**:
  - Best validation path is runtime smoke test of locale search/tooltip behavior plus generator rerun diff.
  - Repository pattern indicates these files are regenerated in bulk, not maintained manually per locale.

