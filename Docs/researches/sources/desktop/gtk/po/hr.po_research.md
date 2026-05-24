# Research: sources/desktop/gtk/po/hr.po

Source group: `group-010660-75521d586b89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/po/hr.po`

**Purpose**
- Croatian (`hr`) localization catalog for GTK/GDK/GSK/tooling UI and error strings.
- Maps `msgid` (source English) to `msgstr` (Croatian) for runtime i18n.

**Important symbols / configuration**
- PO header defines locale behavior and metadata:
  - `Language: hr`
  - `Plural-Forms: nplurals=3; plural=...` (Croatian 3-form plural rule)
  - `POT-Creation-Date: 2022-11-04`, `PO-Revision-Date: 2022-11-05`
- Heavy use of `msgctxt` to disambiguate same English tokens in different UI domains (`keyboard label`, `accessibility`, `printing option`, `paper size`, etc.).
- Source references (`#: path:line`) point to GTK code locations where each string is used.
- Contains active entries plus obsolete history entries prefixed with `#~`.

**Dependencies**
- GNU gettext toolchain (`.po` source -> compiled `.mo` catalogs).
- GTK/GDK runtime localization lookup (domain-based string resolution).
- Depends on source-string stability: changed `msgid` values invalidate previous translations.

**Integration role**
- Provides end-user Croatian text across almost all GTK surfaces shown in this file subset: clipboard/DnD, GL/Vulkan errors, file chooser, print dialogs/backends (CUPS/LPR/file), inspector, accessibility roles/actions, media modules, and developer tools.
- Affects both desktop UI labels and low-level error diagnostics presented to users.

**Risks**
- Quality drift risk: many apparent typos/inconsistencies in Croatian strings (spelling, grammar, mixed untranslated tokens), which can reduce UX clarity.
- Potential stale translations: large obsolete block (`#~`) suggests upstream churn; missing refresh can leave partial coverage.
- Keyboard-label translations are sensitive; over-translation or inconsistent handling of key names can hurt shortcut readability.
- Metadata anomaly (`Repor4-Msgid-Bugs-To`) suggests minor header corruption/noise.

**Study notes**
- Treat as data, not logic: correctness is linguistic + format validity.
- For validation, focus on `msgfmt --check` class issues (plural forms, format placeholders like `%s/%d/%p`, context consistency).
- Prioritize high-impact domains first if reviewing: error paths, file dialogs, print/auth flows, and accessibility strings.

