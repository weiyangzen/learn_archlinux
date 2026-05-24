# Research: sources/desktop/gtk/po/ne.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/ne.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/ne.po/chunk-09cd800840dc-00001-of-00002_research.md` |
| 2 | 262144-331783 | `Docs/researches/chunks/sources/desktop/gtk/po/ne.po/chunk-09cd800840dc-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-09cd800840dc-00001-of-00002`

### `sources/desktop/gtk/po/ne.po` (CHUNK `00001/00002`)
- **Purpose**
  - Nepali (`ne`) gettext catalog for GTK/GDK/GSK/GTK tools UI and error strings.
  - Maps upstream English `msgid` strings to Nepali `msgstr` for runtime localization.

- **Important symbols/configuration**
  - PO header metadata is present and current-looking:
    - `Language: ne`
    - `Plural-Forms: nplurals=2; plural=(n!=1);`
    - `POT-Creation-Date: 2025-02-13`
    - `PO-Revision-Date: 2025-02-23`
    - `X-Generator: Poedit 3.5`
  - Uses key gettext structures:
    - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `paper size`, etc.).
    - `msgid_plural` + `msgstr[0]/[1]` for pluralized messages.
    - Source references (`#:`) tie entries to GTK C/UI files.
    - Flags/comments like `#, c-format`, `#, fuzzy`, and historical `#~` obsolete strings.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and locale loading at runtime.
  - GTK/GDK/GSK source string IDs must remain in sync with this catalog.
  - Formatting safety depends on C-style placeholders (`%s`, `%d`, `%u`, `%p`, positional `%1$s`).

- **Integration role**
  - This file is a localization boundary between GTK code and Nepali UI output.
  - Covers broad modules in this chunk: rendering/backend errors, clipboard/DnD, file chooser, printing stack, inspector tools, builder/image/path/rendernode CLI tools.

- **Risks observed in this chunk**
  - **Untranslated entries**: many `msgstr ""` remain (newer strings, especially graphics/backend/tooling paths).
  - **Potential format risks**: placeholder-heavy strings need strict specifier parity; some complex positional formats are present.
  - **Quality drift indicators**:
    - Some odd punctuation/duplication (`।.` or repeated fragments).
    - Mixed untranslated technical tokens (`None`, `FILE`, command names) may be intentional but inconsistent.
    - `#, fuzzy` entries indicate uncertain mappings.
  - **Chunk limitation**: this is only bytes `0-262144`; full catalog completeness/consistency cannot be concluded yet.

- **Study notes**
  - Prioritize QA on:
    1. all empty `msgstr` entries,
    2. all `c-format` and positional-format strings,
    3. fuzzy entries and strings with context (`msgctxt`) where mistranslation changes UX semantics.
  - Run `msgfmt --check` and a diff-based review against the latest POT before release.

### Chunk 2: `chunk-09cd800840dc-00002-of-00002`

## CHUNK: `sources/desktop/gtk/po/ne.po` (`chunk-09cd800840dc-00002-of-00002`)

### Purpose
This chunk is a Nepali (`ne`) gettext PO localization segment for GTK/GDK desktop UI and runtime error messages, largely covering legacy UI labels, file chooser dialogs, input methods, and image loader/format errors.

### Important symbols / configuration
- Core PO fields: `msgctxt`, `msgid`, `msgstr`, plus plural entries (`msgid_plural`, `msgstr[0/1]`).
- Heavy use of `#~` (obsolete entries): most strings here are retired from active catalogs.
- Frequent `#, fuzzy`: translation marked uncertain/outdated.
- Accelerator markers (`_`) and format placeholders (`%s`, `%d`, `%u`, `%ld`, `%p`) are common and must stay structurally correct.
- Context namespaces include UI domains like `"Stock label"`, `"Action name"`, `"input method menu"`, keyboard labels, and image format diagnostics.

### Dependencies
- Gettext toolchain behavior (`msgfmt`/PO parsing rules, fuzzy/obsolete handling).
- GTK/GDK UI string consumers (dialogs, widgets, accessibility labels, key names).
- GdkPixbuf/image codec modules reflected by errors for PNG/JPEG/GIF/TIFF/XPM/etc.

### Integration role
- Provides Nepali translations for desktop stack messages.
- In this chunk’s state, it functions mostly as historical/archival translation data (because entries are obsolete), useful for migration reference and potential reuse when strings reappear.

### Risks
- High staleness risk: many fuzzy + obsolete strings suggest low active coverage.
- Placeholder mismatch risk in translated runtime errors (`%` tokens must match exactly).
- Mnemonic/access-key drift risk from `_` markers in translated labels.
- Possible encoding/merge artifact at chunk start (`��त्र"`), worth validating file integrity.
- Older terminology may conflict with modern GTK wording (regression in UX consistency).

### Study notes
- Run strict validation (`msgfmt --check --check-format`) on full `ne.po`.
- Quantify active vs obsolete/fuzzy entries before relying on this locale for UI quality.
- If modernizing, reconcile with current upstream POT and prioritize:
  1. Active non-obsolete entries,
  2. Format-string safety,
  3. Accelerator uniqueness in menus/dialogs.
- Treat this chunk as partial view; confirm conclusions against complete file header/metadata (plural rules, charset, revision fields).
