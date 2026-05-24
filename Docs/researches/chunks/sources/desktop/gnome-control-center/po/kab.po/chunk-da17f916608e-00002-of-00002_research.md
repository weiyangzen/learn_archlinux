## Chunk Notes: `sources/desktop/gnome-control-center/po/kab.po` (chunk 2/2)

**Purpose**
- This chunk is the Kabyle (`kab`) gettext catalog segment for GNOME Control Center UI text.
- It localizes strings for multiple modules: `wellbeing`, `wwan` (mobile network), shell/app metadata, shortcuts, and `gvc` mixer status strings.

**Important symbols and localization mechanics**
- `msgid`/`msgstr`: source string to translated string mapping.
- `#, c-format`: format placeholders must be preserved (examples: `%s`, `%u`, `%1$u`).
- `msgid_plural` + `msgstr[0]/[1]`: plural handling used in retry/error and audio I/O count strings.
- `msgctxt`: disambiguation for reused words (example: `"Network mode"` / `"shortcuts dialog"` contexts).
- `#, fuzzy`: present at least once (`Primary S_IM Slot`), indicating uncertain translation needing review.
- Translator comments include strict constraints (e.g., search keywords must keep semicolon delimiters).

**Dependencies and coupling**
- Coupled to many source/UI definitions via references:
  - Blueprint UI files (`*.blp`)
  - C sources (`*.c`, private headers)
  - Desktop/AppStream metadata (`*.desktop.in`, `metainfo.xml`)
  - GSettings schema (`*.gschema.xml`)
- Runtime dependency is gettext/i18n resolution; correctness depends on source-string stability across those modules.

**Integration role**
- Provides user-facing Kabyle text for core settings navigation and critical flows:
  - Wellbeing controls (screen time, breaks)
  - WWAN/SIM unlock/network mode/error states
  - Shell menus/help/search/shortcuts
  - App metadata and GSettings descriptions
- Includes accessibility-relevant text (e.g., chart placeholder/description strings).

**Risks**
- Many `msgstr ""` untranslated entries in this chunk may cause fallback to English and mixed-language UX.
- `fuzzy` entry may be semantically wrong (`Primary S_IM Slot` currently mapped from unrelated prior string history).
- Placeholder integrity risks: mistranslating/reordering `%` tokens can break runtime formatting.
- Underscore mnemonic markers (`_`) may conflict or be dropped, affecting keyboard navigation.
- Structured strings with markup (`<b>...</b>`) and delimiter rules (`;`) are easy to break if edited incorrectly.

**Study notes**
- Prioritize QA on: fuzzy entries, empty `msgstr`, plural forms, and all `c-format` strings.
- Validate accelerator uniqueness in each dialog/panel after translation updates.
- Recheck WWAN/SIM security/error wording for clarity because those flows are high-friction and error-prone.
