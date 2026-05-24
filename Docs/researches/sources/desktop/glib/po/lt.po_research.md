# Research: sources/desktop/glib/po/lt.po

Source group: `group-009957-a0b12bc29095`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/lt.po`

- **Purpose:** Lithuanian (`lt`) gettext catalog for GLib/GIO/GI user-facing strings (errors, CLI help, diagnostics, date/time labels, units). It localizes messages emitted across core runtime, I/O, D-Bus, networking, tooling (`gio`, `gsettings`, `gresource`, schema/resource compilers), and girepository utilities.
- **Important symbols/configuration:**
  - Header metadata tracks translation lifecycle (`POT-Creation-Date: 2026-02-27`, `PO-Revision-Date: 2026-02-28`, translator/team fields).
  - `Plural-Forms: nplurals=3; ...` defines Lithuanian plural logic; many `msgid_plural` entries rely on correct 3-form mapping.
  - Uses `msgctxt` for disambiguation (for example date/time and month-name grammatical forms).
  - Contains active entries plus obsolete history (`#~ msgid/...`) for removed/old upstream strings.
  - Source references (`#: gio/...`, `glib/...`, `girepository/...`) map each string to originating code locations.
- **Dependencies:** GNU gettext PO ecosystem (`xgettext/msgmerge/msgfmt`), GLib i18n plumbing, and upstream POT updates from GLib sources. Formatting safety depends on placeholder parity (`%s`, `%d`, `%u`, `%lu`, escaped newlines).
- **Integration role:** Acts as the Lithuanian localization layer shipped with GLib; compiled catalog is used at runtime/CLI execution to present localized diagnostics and help text. Broad source references show this file is cross-cutting for many subsystems, not just one module.
- **Risks:**
  - Placeholder/format mismatches can cause runtime formatting errors or broken output.
  - Linguistic or terminology inconsistencies in high-volume technical strings can reduce usability.
  - Staleness risk when upstream strings change; fuzzy/obsolete transitions must be managed carefully.
  - Context-sensitive strings (especially date/month forms and pluralized diagnostics) are easy to regress without locale-aware checks.
- **Study notes:**
  - Good file to trace GLib’s externally visible error surface by subsystem via `#:` references.
  - Prioritize QA on plural entries, `msgctxt` variants, and CLI usage/help blocks (many multiline strings).
  - Obsolete block at end is useful for migration history but should be ignored for current runtime behavior.

