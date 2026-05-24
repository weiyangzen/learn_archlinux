# Research: sources/desktop/glib/po/nb.po

Source group: `group-009965-703933c23cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/nb.po`

**Purpose**
- Norwegian Bokmål (`nb`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics, schema/resource tooling output).
- Maps upstream `msgid` (English) to `msgstr` (Norwegian) across many subsystems (`gio`, `glib`, `girepository`).

**Important symbols/configuration**
- PO header defines locale and translation behavior:
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2024-03-01`
  - `PO-Revision-Date: 2024-03-03`
- Uses gettext features:
  - `#, fuzzy` markers for uncertain/outdated translations.
  - `#, c-format` for printf-style placeholders.
  - `msgctxt` for contextualized strings (e.g., month/day names, `format-size`).
  - `msgid_plural` / `msgstr[0..1]` for plural handling.
  - Obsolete history entries prefixed with `#~`.

**Dependencies**
- Depends on gettext toolchain semantics (`msgfmt`, PO syntax rules, format-string validation).
- Bound to upstream source references (`#: gio/...`, `glib/...`) and evolving POT templates.
- Editor metadata indicates Poedit workflow (`X-Generator: Poedit 3.4.2`).

**Integration role**
- Compiled into `.mo` and loaded at runtime to localize GLib/GIO messages in apps/tools (`gio`, `gsettings`, `gdbus`, `glib-compile-*`, etc.).
- Affects both developer-facing CLI help and end-user runtime error text on Norwegian systems.

**Risks**
- Many `fuzzy` entries and some empty `msgstr` values indicate incomplete updates.
- High placeholder risk: `%s/%d/%u/%lu`, quotes, and escaped sequences must match exactly.
- Terminology consistency risk across large surface area (D-Bus/GSettings/networking/file APIs).
- Grammar/typo drift is visible in a few strings; quality review is needed before release.

**Study notes**
- Prioritize clearing `fuzzy` entries touching new semantics (security, D-Bus, schema/resource tooling).
- Run strict checks: format placeholders, plural forms, and msgctxt correctness.
- Review changed upstream strings first (those with previous `#| msgid`) to avoid stale translations.
- Keep technical tokens unchanged (`PATH`, `URI`, `SO_PASSCRED`, option names, schema keys).

