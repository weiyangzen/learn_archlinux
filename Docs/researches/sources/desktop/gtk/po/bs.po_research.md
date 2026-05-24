# Research: sources/desktop/gtk/po/bs.po

Source group: `group-010637-57000b26192d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/bs.po`

**Purpose**
- Bosnian (`bs`) gettext catalog for GTK/GDK user-facing strings (errors, CLI help, accessibility labels, dialogs, printing, file chooser, inspector, input methods, paper sizes, etc.).
- Maps upstream `msgid` text to localized `msgstr` values, including pluralized and context-specific variants.

**Important symbols/configuration**
- Header metadata defines locale behavior:
  - `Language: bs`
  - `Plural-Forms: nplurals=3; ...` (Bosnian 3-form plural rule)
  - Catalog/version timestamps and translator info.
- Uses `msgctxt` heavily (`keyboard label`, `Stock label`, `input method menu`, `print operation status`, etc.) to disambiguate identical source strings.
- Format-sensitive entries include:
  - C-style placeholders (`%s`, `%d`, `%u`, `%p`, `%Y`, etc.)
  - plural blocks (`msgid_plural` + `msgstr[0..2]`)
  - mnemonic markers (`_File`, `_Open`) and ellipsis variants (`…` vs `...`).

**Dependencies / integration role**
- Consumed by GTK i18n runtime (gettext/libintl pipeline) and compiled into binary `.mo` catalogs.
- Referenced across many GTK/GDK modules (`gdk`, `gtk`, `modules/printbackends/*`, `inspector`, accessibility code), so this file is a cross-cutting localization dependency.
- Correctness directly affects UI text rendering, shortcut mnemonics, CLI help output, and formatted runtime messages.

**Risks**
- Placeholder/mnemonic integrity risk: any mismatch in `%` tokens or underscore accelerators can break formatting or UX behavior.
- Quality drift visible in this snapshot (typos/inconsistencies like `nami`, `papir`, `Peogramski`, mixed terminology) may reduce polish and trust.
- Context collisions: same English word appears in multiple contexts; wrong translation in one `msgctxt` can cause semantic errors.
- Legacy surface area is large (deprecated GTK2/3 stock strings included), increasing maintenance burden.

**Study notes**
- Audit mechanically first: placeholder parity, plural form completeness, and `msgctxt` coverage.
- Then review UX-critical domains: file chooser, printing/auth, accessibility action labels, and error dialogs.
- Normalize terminology/style guide (e.g., “datoteka/fajl”, imperative mood, capitalization, ellipsis style) to improve consistency.

