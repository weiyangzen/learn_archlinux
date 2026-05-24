# Research: sources/desktop/plasma-desktop/emojier/data/tg.dict

Source group: `group-011852-10f68429da5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/emojier/data/tg.dict`

- **Purpose**
  - Locale-specific emoji annotation dictionary for **Tajik** (`tg`), consumed by Plasma Emojier at runtime.

- **Important symbols / format**
  - Binary payload produced by `update-emoji-data.py` using `QDataStream(Qt_5_15, LittleEndian)` then `qCompress(...)`.
  - Header bytes start with `00 08 92 15 78 9c ...`:
    - `00 08 92 15` = Qt qCompress stored uncompressed length (`561685`, big-endian).
    - `78 9c` = zlib stream start.
  - After decompress: serialized list of entries `(emoji_utf8, description_utf8, category_int32, annotations_list_utf8)`.

- **Dependencies**
  - Loaded through `EmojiModel` locale lookup (`plasma/emoji/tg.dict`) in `emojierplugin.cpp`.
  - Decoded by `EmojiDict::load()` (`qUncompress` + `QDataStream` read) in `emojidict.cpp`/`emojidict.h`.

- **Integration role**
  - Provides Tajik descriptions/keywords; merged with locale fallback chain and finally `en.dict`.
  - Merge behavior preserves English ordering while replacing fields with localized text where available.

- **Risks**
  - Sensitive to binary schema/version (`Qt_5_15`, little-endian stream layout).
  - Corruption or mismatched generation causes silent data loss or warning paths (missing variants).
  - No direct human diffability; requires regeneration tooling for safe edits.

- **Study notes**
  - Treat as generated artifact, not hand-edited.
  - To inspect content, use the generator/reader code path rather than raw text views.

---

## FILE: `sources/desktop/plasma-desktop/emojier/data/th.dict`

- **Purpose**
  - Locale-specific emoji annotation dictionary for **Thai** (`th`), used by Plasma Emojier search and labels.

- **Important symbols / format**
  - Same binary container as other locale dicts.
  - Header bytes: `00 0c b3 a3 78 9c ...`
    - qCompress uncompressed length: `832419`.
    - zlib signature: `78 9c`.
  - Decompressed structure is the same QDataStream record sequence.

- **Dependencies**
  - Selected by locale resolution in `EmojiModel` (`th.dict`, then generic fallbacks, then `en.dict`).
  - Parsed into `Emoji` objects by stream operators in `emojidict.h`.

- **Integration role**
  - Supplies Thai description and annotation tokens for matching/filtering and UI tooltips.
  - Participates in layered overwrite merge, preserving fallback description from earlier-loaded dicts.

- **Risks**
  - Locale completeness varies; missing entries rely on fallback dicts.
  - Variant consistency matters (skin-tone / two-tone assumptions checked in loader).

- **Study notes**
  - Size is larger than `tg.dict`, suggesting broader localized annotation coverage.
  - Any schema drift in generator breaks all `.dict` consumers simultaneously.

---

## FILE: `sources/desktop/plasma-desktop/emojier/data/ti.dict`

- **Purpose**
  - Locale-specific emoji annotation dictionary for **Tigrinya** (`ti`), used by Plasma Emojier runtime.

- **Important symbols / format**
  - Generated Qt/zlib binary dictionary.
  - Header bytes: `00 0c 18 f8 78 9c ...`
    - qCompress uncompressed length: `792824`.
    - zlib stream prefix present.
  - Contains stream-encoded emoji rows with UTF-8 text fields and category/annotations.

- **Dependencies**
  - Loaded via standard path lookup `plasma/emoji/ti.dict`.
  - Decoding and merge logic shared with all locale dicts in `EmojiDict::load()`.

- **Integration role**
  - Provides Tigrinya-facing descriptions/search terms.
  - Merged into canonical emoji list used by model/delegates, with English fallback safety net.

- **Risks**
  - Binary artifact cannot be safely modified manually.
  - If CLDR source for `ti` is sparse/partial, user-visible mixed-language fallback may occur.

- **Study notes**
  - Similar size class to `th.dict`, but effective coverage depends on CLDR annotation density, not file size alone.
  - Best validation path is runtime locale switch + search/tooltips spot checks, not static file inspection alone.

