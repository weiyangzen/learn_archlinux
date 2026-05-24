# Research: sources/desktop/gtk/gtk/emoji/lt.data

Source group: `group-010589-d0f88a81491f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/emoji/lt.data`

- **Purpose**
  - Binary GTK emoji locale dataset for Lithuanian (`lt`), used for emoji picker/search labels and keywords.
  - Stores per-emoji multilingual metadata (English + localized strings) plus grouping/category IDs.

- **Important symbols / configuration**
  - Encoded as GVariant type `a(aussasasu)` (array of emoji records), where each record contains:
    - `au`: Unicode codepoint sequence (with special handling for FE0F / skin-tone marker slots)
    - `s`: English name
    - `s`: Localized name (Lithuanian here)
    - `as`: English keywords
    - `as`: Localized keywords
    - `u`: group ID (`0..9`, e.g., smileys, people, objects, flags)
  - This exact schema is produced by the converter and consumed by GTK emoji UI/search logic.

- **Dependencies**
  - **Build-time**: generated from Emoji/CLDR JSON (emojibase) via `convert-emoji` (json-glib based).
  - **Runtime**: loaded as GResource bytes and parsed as trusted GVariant by GTK chooser/completion code.

- **Integration role**
  - Lookup path pattern: `/org/gtk/libgtk/emoji/lt.data`.
  - If not pre-embedded, GTK attempts `/usr/share/gtk-4.0/emoji/lt.gresource`, registers it, then loads this data.
  - Language fallback chain: exact locale -> language base -> English (`en`), with English expected to exist.
  - Search matching uses both English and localized names/keywords, so this file directly affects discoverability and UX in Lithuanian environments.

- **Risks**
  - **Schema coupling risk**: producer/consumer both hardcode `a(aussasasu)` and field indexes; format drift breaks loading/search.
  - **Trust assumption**: data is parsed as trusted bytes; corrupted or mismatched externally supplied resources are risky.
  - **Fallback fragility**: missing/corrupt locale file falls back, but missing English can trigger assertion failure.
  - **Localization quality risk**: poor tags/translations reduce search relevance (no code failure, but UX regression).

- **Study notes**
  - File is binary (`file` reports generic “data”), not human-editable; `strings` only gives partial visibility.
  - Regeneration path is through converter pipeline, not manual edits.
  - Quick verification checks:
    - resource presence (`lt.data` / `lt.gresource`)
    - GVariant type compatibility
    - Lithuanian keyword search behavior in emoji chooser/completion.

