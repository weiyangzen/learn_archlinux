## `sources/desktop/gnome-control-center/po/ckb.po` (chunk `262144-268991`)

### Purpose
This chunk is part of the Central Kurdish (`ckb`) gettext catalog for GNOME Control Center.  
It maps English UI/source strings (`msgid`) to Kurdish translations (`msgstr`) for multiple modules.

### Important symbols and configuration
- `#:` source references point to origin files (UI XML, C, schema XML), e.g.:
  - `panels/wacom/...`
  - `shell/cc-application.c`
  - `shell/org.gnome.Settings.gschema.xml`
  - `subprojects/gvc/gvc-mixer-control.c`
- `msgctxt` is used for context-specific strings (shortcut overlay labels).
- `msgid_plural` + `msgstr[0]/msgstr[1]` are plural forms for audio I/O counts.
- `#, c-format` indicates format placeholders must be preserved (`%u`).
- `#~` marks obsolete/removed translations kept for history.

### Dependencies
- GNU gettext tooling and PO/MO compilation pipeline.
- GNOME Control Center panels and shell components consuming translated strings.
- GVC subproject strings (audio mixer) included in the same catalog.

### Integration role
- Provides runtime localization for settings UI, keyboard shortcut help, app metadata, and schema descriptions.
- Keeps translation linkage stable via source-path comments and message keys.

### Risks / quality concerns in this chunk
- Many untranslated entries (`msgstr ""`) remain (notably several Wacom and shell warnings/help/schema descriptions).
- Plural translations for `%u Input/Output` are empty, risking fallback to English or incorrect plural rendering.
- Mixed translated/untranslated UI can create inconsistent user experience.
- Format-sensitive entries (`c-format`) require strict placeholder integrity during future edits.

### Study notes
- This chunk is translation-content only; no executable logic changes.
- Coverage spans Wacom panel, app shell CLI/help strings, development warning text, GSettings schema descriptions, and legacy removed wallpaper strings.
- Obsolete `#~` entries are useful as historical terminology references but not active at runtime.
