# Research: sources/desktop/gtk/gtk/emoji/es.data

Source group: `group-010585-c640c4986748`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/emoji/es.data`

- **Purpose**
  - Binary emoji metadata blob for Spanish (`es`) used by GTK emoji UI/search.
  - Stores localized emoji labels and keywords, plus English fallback strings, grouped for chooser sections.

- **Data shape / important symbols**
  - Encoded as `GVariant` type: `a(aussasasu)`.
  - Per entry tuple fields (from GTK converter contract):
    - `au`: emoji codepoint sequence (with presentation-selector handling details).
    - `s`: English name.
    - `s`: Localized name (Spanish here).
    - `as`: English keywords.
    - `as`: Localized keywords (Spanish).
    - `u`: group id (`0..9`, mapped to chooser categories like people, food, symbols, flags).
  - The raw file content appears as binary with embedded NUL-separated UTF-8 strings (expected for serialized `GVariant`).

- **Dependencies**
  - Runtime consumer: `gtkemojichooser.c` loads/parses this file as `GVariant("a(aussasasu)")`.
  - Resource lookup path: `/org/gtk/libgtk/emoji/es.data`.
  - Packaging path for external locale bundle: `/usr/share/gtk-4.0/emoji/es.gresource`.
  - Source provenance: generated from emojibase JSON (`data.raw.json`) via `emoji/convert-emoji.c`.

- **Integration role**
  - Participates in language selection chain:
    - exact UI language (e.g. `es-*`) -> base language (`es`) -> fallback `en`.
  - Feeds:
    - Emoji rendering list population by group.
    - Search matching against both English and localized names/keywords.

- **Risks**
  - **Schema coupling risk**: any format drift from `a(aussasasu)` breaks chooser parsing/search behavior.
  - **Generation sync risk**: if localized/emojibase data changes but `.data` is stale, search quality and labels degrade.
  - **Localization consistency risk**: keyword quality directly impacts discoverability; typo/inconsistent tagging reduces hit rate.
  - **Resource deployment risk**: missing `es.gresource` at install path causes runtime fallback to English.

- **Study notes**
  - Do not hand-edit this file; regenerate with `emoji/convert-emoji.c`.
  - For inspection/debugging, generate JSON output with converter (`OUTPUT.json`) to view tuples clearly.
  - When validating locale behavior, test:
    - language resolution (`es`, `es-XX`),
    - category mapping via group ids,
    - search hits for Spanish terms and accented variants.

