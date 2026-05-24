# Research: sources/desktop/gtk/po/sv.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/sv.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/sv.po/chunk-5ec836ddebc6-00001-of-00002_research.md` |
| 2 | 262144-264050 | `Docs/researches/chunks/sources/desktop/gtk/po/sv.po/chunk-5ec836ddebc6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5ec836ddebc6-00001-of-00002`

### `sources/desktop/gtk/po/sv.po` (chunk 1/2) — Research Notes

**Purpose**
- Swedish localization catalog for GTK (`Language: sv`) covering runtime UI, accessibility labels, error messages, dialogs, print stack, inspector, and CLI tooling text.
- Maps English source strings (`msgid`) to Swedish translations (`msgstr`) for user-facing output across GTK/GDK/GSK and tools.

**Important symbols/configuration**
- Gettext PO metadata is present and current to early 2026:
  - `Project-Id-Version: gtk`
  - `POT-Creation-Date: 2026-02-25`
  - `PO-Revision-Date: 2026-02-27`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses core PO constructs extensively:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `printer option`).
  - `msgid_plural`/`msgstr[0..1]` for plural handling.
  - `#, c-format` and printf placeholders (`%s`, `%d`, `%u`, `%p`, etc.).
  - Obsolete entries marked with `#~` retained as history.
- Contains translator instructions that are behavior-sensitive (calendar week start, date/time formats, protocol literals like `ftp://`, `%d` vs `%Id`, etc.).

**Dependencies**
- Depends on gettext toolchain semantics (PO parsing, plural rules, format checks).
- Coupled to source references (`#:`) in GTK/GDK/GSK code and `.ui` files; translation usage spans:
  - platform backends (`x11`, `wayland`, `win32`, `macos`, `android`)
  - rendering stacks (OpenGL/EGL/GLX/Vulkan)
  - file chooser, places sidebar, printing backends (CUPS/CPDB/file/win32)
  - inspector and command-line tools (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, etc.).

**Integration role**
- Serves as a central i18n layer enabling Swedish UX consistency across both GUI widgets and diagnostic/tool output.
- Critical for accessibility and keyboard/accelerator usability via context-specific labels and action descriptions.
- Impacts platform-specific error clarity (clipboard, DnD, GL/Vulkan init, print/auth flows).

**Risks / quality concerns**
- High placeholder-risk surface: any mismatch in `c-format` strings can cause runtime formatting failures.
- Accelerator/menu mnemonic collisions possible due to `_` markers and translated wording.
- Context-sensitive strings (same English word in different `msgctxt`) can regress if edited without context awareness.
- Locale-behavior strings (calendar tokens, time/date formats, protocol examples) are easy to mistranslate and can break UX logic.
- Obsolete `#~` entries are large; risk of confusion during maintenance if stale wording is copied back inadvertently.

**Study notes**
- Treat this as a partial view (chunk 1/2); final conclusions should be confirmed against chunk 2 for completeness.
- Prioritize validation passes with format/plural checks when updating:
  - focus on `#, c-format`, plural entries, and translator-comment-constrained strings.
- If auditing quality, sample-check high-impact domains first: file chooser flows, printing/auth dialogs, accessibility role/action names, and GL/Vulkan/backend error paths.

### Chunk 2: `chunk-5ec836ddebc6-00002-of-00002`

## `sources/desktop/gtk/po/sv.po` (chunk `5ec836ddebc6-00002-of-00002`)

### Purpose
This chunk is part of GTK’s Swedish (`sv`) gettext catalog, mapping English UI/error strings (`msgid`) to Swedish translations (`msgstr`).

### Important symbols / configuration
- Gettext PO structure is visible: `msgid` + `msgstr`.
- Most entries in this chunk are marked `#~`, meaning **obsolete/deprecated translations** retained for history/merge context.
- Contains format-bearing strings with placeholders (e.g. `%s`, `%d`) that must stay structurally identical in translation.
- Contains mnemonic/accelerator notation (`_Customize` -> translated with `_` marker in Swedish).
- Includes typographic conventions used in locale text (Swedish wording, Unicode quotes, ellipsis).

### Dependencies
- GNU gettext toolchain (`msgfmt`, merge/update tooling) for validation and compilation.
- GTK i18n runtime loading locale catalogs at runtime.
- Upstream source strings from GTK components (inspector/debug UI, builder/parser diagnostics, file/font chooser text).

### Integration role
- Provides localized text surfaced in desktop UI and diagnostic messages.
- Even though these are mostly obsolete entries, they influence translator workflow and future fuzzy/merge matching when source strings reappear or evolve.

### Risks
- Placeholder drift risk (`%s`, `%d`) if translations are edited incorrectly.
- Mnemonic conflicts or broken accelerators due to underscore placement.
- Obsolete strings can hide stale terminology if reactivated without review.
- Chunk starts mid-line (`sgstr ...`), so this view alone cannot confirm local syntactic integrity around the boundary.

### Study notes
- This segment is dominated by legacy strings for GTK inspector/debug and parser error messaging.
- If auditing quality, prioritize:
  1. Placeholder parity checks.
  2. Mnemonic consistency.
  3. Whether obsolete entries should remain or be pruned in maintenance workflow.
