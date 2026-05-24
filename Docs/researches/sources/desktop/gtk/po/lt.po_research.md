# Research: sources/desktop/gtk/po/lt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/lt.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/lt.po/chunk-69420986e4ef-00001-of-00002_research.md` |
| 2 | 262144-269200 | `Docs/researches/chunks/sources/desktop/gtk/po/lt.po/chunk-69420986e4ef-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-69420986e4ef-00001-of-00002`

## `sources/desktop/gtk/po/lt.po` (chunk `chunk-69420986e4ef-00001-of-00002`, bytes `0-262144`)

**Purpose**
- Lithuanian (`lt`) gettext catalog for GTK/GDK/GSK user-facing strings.
- Localizes runtime errors, UI labels, accessibility terms, printing dialogs, file chooser text, inspector/tooling messages, and backend-specific diagnostics.

**Important symbols / configuration**
- Standard PO structure: `msgid` (source), `msgstr` (translation), with metadata header.
- Key header config:
  - `Language: lt`
  - `Plural-Forms: nplurals=3; ...` (Lithuanian plural logic)
  - `POT-Creation-Date: 2026-02-20`, `PO-Revision-Date: 2026-02-23`
- `msgctxt` is heavily used to disambiguate same English tokens across domains (e.g., `keyboard label`, `accessibility`, `printer option`).
- `msgid_plural` + `msgstr[0..2]` used for count-sensitive strings.
- `#, c-format` marks format-checked entries with placeholders (`%s`, `%d`, `%u`, `%p`, etc.).
- Contains active entries plus obsolete historical entries (`#~`).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and PO editors (header notes `Poedit 3.8`).
- Tight coupling to GTK source references (`#: ...`) across `gdk/`, `gtk/`, `gsk/`, and `tools/`.
- Runtime dependency on locale loading (compiled `.mo` from this `.po`).

**Integration role**
- Single locale layer for many subsystems: rendering/OpenGL/Vulkan errors, clipboard/DnD, file/print dialogs, accessibility roles/actions, inspector UI, command-line tool help.
- Ensures Lithuanian UX consistency across Linux/Wayland/X11, Windows, macOS, Android paths represented in referenced strings.

**Risks**
- Placeholder integrity risk in `c-format` strings (type/order mismatches break output or crash paths).
- Mnemonic/accelerator risk (`_` markers) causing conflicts or lost shortcuts.
- Context-sensitive mistranslations can regress semantics (e.g., accessibility role names, printer options).
- Some entries appear intentionally untranslated (key labels/technical tokens); accidental “translation” of such tokens can break conventions.
- Obsolete `#~` blocks can create maintenance noise if reintroduced incorrectly.

**Study notes**
- Treat this chunk as a **partial view** (chunk 1/2), not full-file completeness.
- For validation focus: `msgfmt --check --check-format`, plural-rule correctness, accelerator uniqueness, and terminology consistency in high-impact surfaces (file chooser, print, accessibility, diagnostics).

### Chunk 2: `chunk-69420986e4ef-00002-of-00002`

### CHUNK Notes — `sources/desktop/gtk/po/lt.po` (bytes 262144–269200)

**Purpose**
- This chunk is a Lithuanian gettext catalog segment for GTK UI strings.
- It is almost entirely `#~`-prefixed obsolete/fuzzy-removed entries, indicating historical translations retained in PO history but not currently active in runtime lookup.

**Important symbols / configuration**
- `msgctxt`: disambiguates identical English source strings by domain (e.g., `"Color name"`, `"switch"`, `"paper size"`, `"progress bar label"`).
- `msgid` / `msgstr`: source-to-Lithuanian mapping pairs.
- `#~`: marks deprecated/removed translation units; tooling may keep them for translator reference.
- Format placeholders present: `%s`, `%d`, `%P`, and literal `%%`; these require exact placeholder compatibility.
- Mnemonic markers appear in UI labels (e.g., `_Customize`, `_Location:`), where underscore placement affects keyboard accelerators.

**Dependencies**
- GNU gettext PO toolchain (`msgfmt`, `msgmerge`, translation extraction/update flow).
- GTK i18n runtime that resolves strings by `msgid` + optional `msgctxt`.
- Upstream GTK source strings: if source text/context changes, these entries can become obsolete (as seen here).

**Integration role**
- Provides localized text for varied GTK subsystems reflected in this chunk: color names, inspector/debug UI, file/network dialogs, OpenGL capability errors, paper sizes, and accessibility/progress labels.
- Because entries are obsolete, this chunk primarily serves translator memory and migration support rather than active UI output.

**Risks**
- Placeholder drift risk if obsolete strings are reactivated without validating `%` tokens against current source.
- Context-sensitive collisions if `msgctxt` is lost during merge/reuse.
- Mnemonic conflicts (`_`) and non-ASCII glyph choices (e.g., switch symbols) may cause UI inconsistency if revived without QA.
- Some technical strings reference platform-specific APIs/extensions; outdated wording may no longer match current behavior.

**Study notes**
- If auditing active localization quality, filter out `#~` entries first to avoid false positives.
- For reactivation, prioritize checks on:
  1. Placeholder parity (`%d/%s/%%`),
  2. Context correctness (`msgctxt`),
  3. Accelerator keys (`_`),
  4. Terminology freshness for GL/OS/network terms.
