## `sources/desktop/gtk/po/sr.po` (CHUNK `00001/00002`)

### Purpose
Serbian (`sr`) localization catalog for GTK/GDK/GSK and related GTK tools.  
This chunk contains translated UI strings, errors, accessibility labels, print-dialog text, and CLI help text.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+ 2.14`
  - `POT-Creation-Date: 2025-11-04`
  - `PO-Revision-Date: 2025-11-05`
  - `Language: sr`
  - `Plural-Forms: nplurals=4; ...`
- Standard gettext units:
  - `msgid` / `msgstr`
  - `msgid_plural` + `msgstr[0..3]` (Serbian 4-form plural logic)
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `printing option`, etc.)
- Source anchors:
  - `#:` references to upstream C/UI files and line numbers (traceability to call sites).
- Obsolete history at end:
  - `#~` entries indicate removed/legacy strings kept for translator history.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale runtime lookup.
- GTK/GDK source extraction pipeline that regenerates POT and merges this PO.
- UI XML (`.ui`) and C sources referenced in comments for context-sensitive translation.

### Integration role
- Feeds Serbian runtime localization across:
  - Core runtime errors (clipboard, OpenGL/Vulkan, file chooser, DnD, printing).
  - Accessibility role/action names.
  - Inspector/debug UI.
  - GTK command-line tools/help output.
- Acts as a cross-module i18n layer, not business logic; correctness directly affects end-user UX and diagnostics.

### Risks observed in this chunk
- Placeholder/format integrity risk (`%s`, `%d`, `%u`, `%p`, `%lx`) must exactly match source.
- Mnemonic accelerator risk (`_` markers) can conflict or be lost.
- Markup-sensitive strings (`<a href=...>`) require exact tag/placeholder preservation.
- Terminology/style inconsistency risk across very broad domains (GUI, graphics, printing, CLI).
- Mixed-script/typo artifacts are visible in places (likely legacy edits), which may reduce polish.

### Study notes
- For QA focus first on:
  1. Plural entries with 4 forms.
  2. C-format and markup-bearing strings.
  3. High-frequency UI areas (`gtkfilechooser*`, `gtkprint*`, inspector labels).
- This is only chunk 1 of 2, so coverage of the file is partial; final consistency checks need full-file pass.
