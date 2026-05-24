# Research: sources/desktop/plasma-desktop/emojier/data/sl.dict

Source group: `group-011848-f488b297c802`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/emojier/data/sk.dict`

- **Purpose**: Slovak emoji annotation dictionary for Plasma Emojier (`sk` locale), generated data (not hand-edited source).
- **Important symbols/config**:
  - Binary starts with Qt `qCompress` payload (`78 9c`), then serialized `QList<Emoji>` layout.
  - Parsed header count: **3779 emoji entries**; first entry `😀` with Slovak description `škeriaca sa tvár`.
  - Generator config comes from [`update-emoji-data.py`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/update-emoji-data.py): `EMOJI_VERSION=16.0`, `CLDR_VERSION=46.0`, stream format `QDataStream Qt_5_15 + LittleEndian`.
- **Dependencies**:
  - Unicode emoji-test data + CLDR annotations/annotationsDerived at generation time.
  - Runtime decode path in [`emojidict.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp) via `qUncompress` + `QDataStream`.
- **Integration role**:
  - Installed by [`data/CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/CMakeLists.txt) into `.../share/plasma/emoji`.
  - Selected by locale fallback logic in [`emojierplugin.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp); merged with generic + `en.dict` fallback.
- **Risks**:
  - Opaque binary artifact; hard to review in diffs and easy to corrupt if written with wrong stream/version/endian settings.
  - No explicit schema/version marker inside payload beyond assumed Qt serialization contract.
- **Study notes**:
  - Safe inspection path: decompress + parse first fields (count, emoji, description, category, annotations) to validate structure.
  - Treat as generated output; edits should be done via generator script, not manual byte edits.

## FILE: `sources/desktop/plasma-desktop/emojier/data/sl.dict`

- **Purpose**: Slovenian emoji annotation dictionary (`sl` locale) for Plasma Emojier search/tooltips.
- **Important symbols/config**:
  - Same Qt-compressed serialized structure as other `*.dict` files.
  - Parsed header count: **3767 emoji entries**; first entry `😀` description `režeči obraz`.
  - Produced by the same generator/versions and stream settings as above.
- **Dependencies**:
  - Same upstream sources (Unicode emoji data + CLDR annotations) and Qt serialization APIs.
- **Integration role**:
  - Runtime locale candidate loaded through [`emojierplugin.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp), then merged with broader fallback dictionaries.
- **Risks**:
  - Entry count differs from `sk/so`, indicating locale coverage variance; fallback to English is required for completeness.
  - Binary-only updates can hide semantic changes unless decoded/validated.
- **Study notes**:
  - When coverage or UX issues appear, compare decoded entry counts and missing descriptions against `en.dict` fallback behavior.

## FILE: `sources/desktop/plasma-desktop/emojier/data/so.dict`

- **Purpose**: Somali emoji annotation dictionary (`so` locale) used by Plasma Emojier.
- **Important symbols/config**:
  - Same `qCompress` + `QDataStream` binary format.
  - Parsed header count: **3779 emoji entries**; first entry `😀` description `dareenka wajiga`.
  - Generated under the same emoji/CLDR version pins and serializer configuration.
- **Dependencies**:
  - Depends on generator pipeline and Qt decode path identical to other locale dicts.
- **Integration role**:
  - Acts as locale-specific overlay in the dict load chain, with `en.dict` always appended as fallback.
- **Risks**:
  - If generator versions or Qt stream settings change without coordinated regen, runtime parse/semantic mismatches can occur.
  - Binary artifacts are large and non-diffable; CI/regression checks should validate successful load and expected counts.
- **Study notes**:
  - Useful quick integrity checks: magic bytes, decompression length consistency, entry count, first-record decode, and successful model load in Emojier runtime.

