# Research: sources/desktop/plasma-desktop/emojier/data/ar_SA.dict

Source group: `group-011819-622138dd35ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/emojier/data/ar.dict`
- **Purpose**: Arabic emoji annotation dictionary consumed by Plasma Emojier search/tooltips.
- **Important data shape**: Binary `qCompress` payload; decoded record count is **3779**. Each record is `(emoji UTF-8 bytes, localized description, int32 category, annotations list)`.
- **Dependencies/config**: Generated from Unicode CLDR + `emoji-test.txt` (script constants pin Emoji `16.0`, CLDR `46.0`), and read with `QDataStream::Qt_5_15` + little-endian.
- **Integration role**: Locale-specific first-choice dictionary for `ar`; used before parent-locale and `en` fallback dictionaries.
- **Risks**: Binary blob is not review-friendly; format is tightly coupled to reader/generator contract (Qt stream version + ordering); regeneration with changed upstream data can alter search behavior.
- **Study notes**: This file is “full” coverage (same record count as `en`-like full locales), so it likely defines primary Arabic descriptions rather than sparse overrides.

### FILE: `sources/desktop/plasma-desktop/emojier/data/ar_SA.dict`
- **Purpose**: Regional Arabic (Saudi Arabia) override dictionary.
- **Important data shape**: Same binary format; decoded record count is **6** (very small, partial override set).
- **Dependencies/config**: Same generator/reader contract as above.
- **Integration role**: Loaded first for `ar_SA`, then merged with `ar` and finally `en` fallback.  
  - **Inference from loader behavior**: tiny file is intended to override a few terms while relying on broader `ar.dict`.
- **Risks**: Sparse locale file quality depends on fallback chain; if merge semantics change, regional wording may be lost.
- **Study notes**: Good candidate for targeted localization QA because tiny overrides are high-impact and easy to regress.

### FILE: `sources/desktop/plasma-desktop/emojier/data/as.dict`
- **Purpose**: Assamese emoji annotation dictionary for Emojier.
- **Important data shape**: Same binary format; decoded record count is **3779** (full-size locale).
- **Dependencies/config**: Same CLDR/Emoji generation pipeline and Qt stream compatibility contract.
- **Integration role**: Primary dictionary for `as`, with fallback to parent/en only for gaps.
- **Risks**: Same binary-format coupling and upstream-data drift risk; search relevance depends on annotation completeness/quality.
- **Study notes**: Full record count suggests broad localization coverage.

### FILE: `sources/desktop/plasma-desktop/emojier/data/ast.dict`
- **Purpose**: Asturian emoji annotation dictionary.
- **Important data shape**: Same binary format; decoded record count is **281** (partial coverage).
- **Dependencies/config**: Same pipeline and binary contract.
- **Integration role**: Partial locale overlay; Emojier relies heavily on fallback dictionaries for missing entries.
  - **Inference from loader behavior**: many emoji descriptions/annotations will come from fallback locale(s), with Asturian entries replacing only available matches.
- **Risks**: Mixed-language UX in search/tooltips is likely if fallback dominates; localization consistency can vary by category.
- **Study notes**: This is a high-value file for coverage expansion if Asturian UX is a priority.

### FILE: `sources/desktop/plasma-desktop/emojier/data/az.dict`
- **Purpose**: Azerbaijani emoji annotation dictionary.
- **Important data shape**: Same binary format; decoded record count is **3779** (full-size locale).
- **Dependencies/config**: Same CLDR/Emoji + Qt stream format contract.
- **Integration role**: Primary dictionary for `az`, merged with fallback only for missing fields.
- **Risks**: Same as other full dictionaries: opaque diffing, format-coupling, and upstream regeneration churn.
- **Study notes**: Full dataset indicates this locale is likely stable for localized emoji search.

---

**Cross-file integration anchors**
- Loader/merge logic: [/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp](file:///home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.cpp)
- Data format contract: [/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.h](file:///home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojidict.h)
- Locale fallback chain (`locale -> parents -> en`): [/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp](file:///home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/emojierplugin.cpp)
- Generator/source versions: [/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/update-emoji-data.py](file:///home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/update-emoji-data.py)

