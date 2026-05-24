# Research: sources/desktop/plasma-desktop/emojier/data/ta.dict

Source group: `group-011851-35b80ebc5a21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/plasma-desktop/emojier/data/ta.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/ta.dict)
- **Purpose**: Tamil locale emoji dictionary payload for Emojier search/display metadata (localized description + annotations).
- **Important symbols/configuration**: No readable in-file symbols (binary blob). Effective format is defined externally in [update-emoji-data.py](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/update-emoji-data.py) and [emojidict.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp): `qCompress` + `QDataStream(Qt_5_15, LittleEndian)`.
- **Dependencies**: Generated from Unicode Emoji test data and CLDR annotations (script constants currently `EMOJI_VERSION=16.0`, `CLDR_VERSION=46.0`).
- **Integration role**: Installed via [data/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/CMakeLists.txt) into `plasma/emoji/ta.dict`; loaded by locale resolution in [emojierplugin.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp), then merged with fallback `en.dict`.
- **Risks**: Binary format coupling to loader assumptions; corruption/partial generation is hard to diagnose by inspection; locale data completeness depends on upstream CLDR coverage.
- **Study notes**: File is opaque binary (`file` reports `data`, size `95,204` bytes). To audit content, use the same Qt stream decode path rather than text tools.

## FILE: [sources/desktop/plasma-desktop/emojier/data/te.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/te.dict)
- **Purpose**: Telugu locale emoji dictionary payload for Emojier localized labels/keywords.
- **Important symbols/configuration**: Same serialized schema as `ta.dict`; no standalone in-file metadata beyond compressed stream bytes.
- **Dependencies**: Same generator pipeline and upstream sources as above (Unicode emoji-test + CLDR annotations/derived annotations).
- **Integration role**: Installed to `plasma/emoji/te.dict`; selected for `te` locale and merged with generic/fallback dictionaries in reverse-load order to preserve English ordering while overriding localized text.
- **Risks**: Same format/version fragility; locale mismatch/absence falls back to broader locale or English, potentially hiding bad Telugu data until runtime.
- **Study notes**: Opaque binary (`file` => `data`, size `116,759` bytes). Larger size than `ta.dict` likely reflects more/longer localized annotation strings, but exact cause requires decode.

