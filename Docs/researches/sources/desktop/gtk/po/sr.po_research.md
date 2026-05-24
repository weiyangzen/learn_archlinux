# Research: sources/desktop/gtk/po/sr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/sr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/sr.po/chunk-2d34c17bc358-00001-of-00002_research.md` |
| 2 | 262144-304006 | `Docs/researches/chunks/sources/desktop/gtk/po/sr.po/chunk-2d34c17bc358-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2d34c17bc358-00001-of-00002`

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

### Chunk 2: `chunk-2d34c17bc358-00002-of-00002`

### `sources/desktop/gtk/po/sr.po` (chunk `2d34c17bc358-00002-of-00002`)

- **Purpose**
  - Serbian (`sr`, Cyrillic) gettext catalog content for GTK desktop strings.
  - This chunk is dominated by **obsolete entries** (`#~`), i.e. historical translations retained in the PO file but typically not emitted into active MO output.

- **Important symbols/configuration**
  - PO primitives: `msgctxt`, `msgid`, `msgstr`.
  - Obsolete markers: `#~` on whole entries; previous-source markers like `#~| msgid`.
  - Quality marker: `#, fuzzy` appears for at least one obsolete item.
  - UI accelerator conventions are present in translations via `_` (mnemonics), e.g. stock labels.
  - Format placeholders appear across messages (`%s`, `%d`, `%p`, `%%`) and must stay structurally aligned with source strings.
  - Context namespaces include `"Script"`, `"Stock label"`, `"Action name"`, `"Action description"`, `"Color name"`, etc., which disambiguate same English source text.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, PO parsing rules).
  - GTK/GDK source message domains that originally emitted these strings.
  - Runtime locale loading path where compiled `.mo` files are consumed.

- **Integration role**
  - Serves as localization history/reference for Serbian UI/system strings (menus, dialogs, accessibility labels, debug/GL/GDK text, file chooser, print workflow, inspector labels).
  - Even if obsolete entries are inactive, they help translators recover prior terminology and consistency during future msgmerge cycles.

- **Risks**
  - Obsolete-heavy section can hide stale terminology and outdated platform references (`GTK+`, legacy APIs).
  - Placeholder/accelerator drift risk if entries are reactivated or copied without validation.
  - Some visible typo/inconsistency risk in old translations (historical strings may not meet current style quality).
  - Context-sensitive terms (e.g., navigation/media `_Forward`) can diverge semantically if reused outside context.

- **Study notes**
  - Treat this chunk as **translation history**, not current effective UI text.
  - If auditing localization quality, prioritize non-`#~` active entries first, then mine obsolete ones for terminology reuse.
  - When reviving strings, verify:
    - placeholder parity,
    - mnemonic collisions,
    - context correctness (`msgctxt`),
    - modern GTK wording conventions.
