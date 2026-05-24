# Research: sources/desktop/gnome-control-center/po/ckb.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ckb.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ckb.po/chunk-8ece63213a81-00001-of-00002_research.md` |
| 2 | 262144-268991 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ckb.po/chunk-8ece63213a81-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8ece63213a81-00001-of-00002`

## CHUNK Notes — `sources/desktop/gnome-control-center/po/ckb.po` (bytes 0–262144)

### Purpose
- Kurdish (Sorani, `ckb`) localization catalog for GNOME Control Center.
- Maps English `msgid` UI strings to Sorani `msgstr` across many panels (Applications, Network, Power, Privacy, Users, Printers, etc.).
- Includes metadata used by gettext tooling (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms`, `Language`).

### Important symbols/configuration
- `msgid` / `msgstr`: core translation pairs.
- `msgctxt`: disambiguates same English text in different contexts (for example status labels and keybinding/search contexts).
- `#, c-format`: indicates format placeholders must be preserved (`%s`, `%d`, `%i`, etc.).
- `Plural-Forms: nplurals=2; plural=n != 1;`: defines Sorani plural rule.
- Source references (`#: panels/...`) tie each string to C, UI XML, desktop entry, or policy files.
- Translator comments include critical constraints:
  - Do not translate icon names.
  - Preserve semicolon-delimited search keywords.
  - Preserve markup/links (`<a href=...>`) and accelerator underscores (`_`).

### Dependencies and integration role
- Consumed by gettext/i18n build pipeline (PO -> MO) and loaded at runtime by `gnome-control-center`.
- Depends on stable source `msgid`s from C/GTK UI files and `.desktop` metadata.
- Integration-sensitive with GTK/Pango markup, keyboard accelerators, and format placeholders.

### Risks observed in this chunk
- Multiple untranslated entries (`msgstr ""`) remain; UI will fall back to English for those strings.
- Some “do not translate icon name” entries appear translated (for example icon-name-like tokens), which can break icon lookup/search behavior.
- Inconsistency risk in technical terminology (network/security/power terms) across panels.
- High breakage risk if translators alter placeholders, HTML-like tags, `%` formats, or semicolon search-token structure.
- Chunk ends mid-entry (partial file view), so validation must be done on full file before conclusions about completeness.

### Study notes
- Prioritize QA checks for:
  - `msgfmt --check` format/placeholder validity.
  - Accelerator collisions (`_`) in same dialog.
  - Icon-name and keyword-list compliance comments.
  - Consistency for repeated core terms (`Network`, `Privacy`, `Settings`, security states).
- Because this is chunk `1/2`, cross-check continuation chunk for plural blocks and unfinished entries before final localization assessment.

### Chunk 2: `chunk-8ece63213a81-00002-of-00002`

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
