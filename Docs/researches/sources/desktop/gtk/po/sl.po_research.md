# Research: sources/desktop/gtk/po/sl.po

Source group: `group-010698-978170bf1ce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/sl.po`

**Purpose**
- Slovenian (`sl_SI`) gettext catalog for GTK/GDK/GSK/tooling UI and runtime messages.
- Localizes user-facing strings across broad surface areas: clipboard/DnD, GL/Vulkan errors, file chooser, printing stack, accessibility roles/actions, inspector, and CLI tools.

**Important symbols/configuration**
- Standard PO header metadata is present and current:
  - `Project-Id-Version: gtk+ master`
  - `POT-Creation-Date: 2026-04-30`
  - `PO-Revision-Date: 2026-05-01`
  - `Language: sl_SI`
- Plural rule is critical and nontrivial:
  - `Plural-Forms: nplurals=4; plural=(n%100==1 ? 1 : n%100==2 ? 2 : n%100==3 || n%100==4 ? 3 : 0);`
- Heavy use of:
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `print option`, etc.)
  - `c-format` and positional placeholders (`%s`, `%d`, `%1$s/%2$s`)
  - plural entries (`msgid_plural` + `msgstr[0..3]`)

**Dependencies**
- Gettext PO toolchain (`msgfmt`, `msgmerge`, PO editors).
- Tight coupling to GTK source references (`#: path:line`) from many modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`).
- Runtime formatting correctness depends on GLib/GTK i18n handling and exact placeholder preservation.

**Integration role**
- Acts as the Slovenian localization layer consumed by GTK at runtime.
- Bridges low-level backend diagnostics and high-level UI text into a single locale artifact.
- Supports both desktop UX strings and developer-facing CLI/tool messages in the same catalog.

**Risks observed**
- Translation consistency drift across huge scope (style, terminology, capitalization).
- Placeholder/plural correctness risk due to complex formatting and 4-form plural logic.
- A few likely quality issues visible in excerpt (examples): untranslated/awkward terms (`Begin`, `Next`), possible typo (`libEL` vs `libEGL`), and at least one semantic inversion (`Enabled` translated as `Onemogočeno`).
- Context collisions if identical English strings are translated differently without `msgctxt`.

**Study notes**
- Prioritize automated checks: `msgfmt --check --check-format`.
- Audit high-risk groups first: `c-format` strings, plurals, and `msgctxt`-sensitive entries.
- For review passes, split by domain (printing, file chooser, inspector, accessibility) to enforce terminology consistency.
- Compare unchanged English tokens and suspicious inversions against upstream intent before release.

