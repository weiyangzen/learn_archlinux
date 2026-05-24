## `sources/desktop/gtk/po/es.po` (chunk `00001/00002`)

**Purpose**
- Spanish (`es_ES`) gettext catalog for GTK/GDK/GSK and bundled GTK tools.
- Maps English `msgid` strings to localized `msgstr` used at runtime in dialogs, errors, accessibility labels, print UI, file chooser UI, inspector UI, and CLI tool output.

**Important symbols/configuration**
- Header metadata:
  - `Project-Id-Version: gtk+.master`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-23`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
  - `Language: es_ES`
- Context-sensitive keys via `msgctxt` (notably `keyboard label`, `accessibility`, `printer option`, `OpenType layout`, etc.).
- Pluralized entries via `msgid_plural` + `msgstr[0/1]`.
- Source mapping comments (`#: path:line`) tie each string to concrete GTK/GDK source locations.
- Contains active entries plus obsolete/fuzzy history block (`#~`, `#, fuzzy`) in this chunk.

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and GTK build i18n pipeline.
- Tight coupling to upstream source strings; changes in `msgid` invalidate translations until merge/update.
- Runtime UX depends on UI markup conventions in strings (accelerator underscores, `%` placeholders, punctuation, escaped quotes).

**Integration role**
- High-impact localization surface: backend/runtime errors, file management, printing stack, accessibility semantics, inspector diagnostics, and developer tools.
- One catalog serves many modules (`gdk/*`, `gtk/*`, `gtk/print/*`, `tools/*`), so regressions here propagate broadly across desktop behavior and diagnostics.

**Risks observed in this chunk**
- Translation quality inconsistencies/likely typos in live entries (examples visible in chunk): malformed words, odd suffixes, inconsistent terminology/capitalization.
- Potential semantic mistranslations in accessibility roles and technical labels (high risk for assistive UX and developer debugging).
- Placeholder/format-string risk (`%s`, `%d`, `%u`, positional `%1$s`, escaped `%`): any mismatch can cause runtime formatting errors.
- Accelerator conflicts and keyboard label conventions (`_` markers, short labels like `KP`, `Ctrl`, `Shift`) may cause UX collisions.
- Mixed encoding/diacritic anomalies appear in some strings; can affect rendering/search consistency.
- Obsolete fuzzy block is large; risk of stale terminology leaking if not cleaned during maintenance.

**Study notes**
- For this file, prioritize QA on:
  - `msgctxt "accessibility"` and role/action strings.
  - Format-specifier parity between `msgid` and `msgstr`.
  - Accelerator uniqueness in menus/dialogs.
  - Consistency of technical terms (`backend`, `render`, `clipboard`, `Vulkan/OpenGL`).
- Run strict validation (`msgfmt --check --check-format`) and targeted linguistic review of high-visibility flows (file chooser, print dialog, inspector, error paths).
- Since this is chunk 1/2, confirm whether later chunk introduces additional domains or corrections before final conclusions.
