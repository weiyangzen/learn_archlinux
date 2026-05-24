# Research: sources/desktop/glib/po/eu.po

Source group: `group-009935-e8b434952f93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/eu.po`

**Purpose**
- Basque (`eu`) gettext catalog for GLib/GIO/GObject-introspection user-facing strings (errors, CLI help, diagnostics, date/time labels, units).
- Localizes messages emitted across many GLib subsystems without changing code behavior.

**Important symbols and configuration**
- PO header defines project/versioning and locale behavior:
  - `Project-Id-Version: glib master`
  - `POT-Creation-Date: 2026-02-13`
  - `PO-Revision-Date: 2026-02-16`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` with indexed `msgstr[0]`, `msgstr[1]`
  - `msgctxt` for context-specific strings (for example date/time month/weekday forms).
- Format-sensitive entries are marked `#, c-format`; placeholders (`%s`, `%d`, `%u`, `%lu`, etc.) must remain structurally compatible with source.
- Source references (`#: gio/...`, `glib/...`, `girepository/...`) map each string to originating C files.
- Contains obsolete historical entries marked `#~` and previous-string hints `#|`.

**Dependencies**
- Depends on gettext tooling and GLib i18n integration (`_()`, `N_()`, domain loading).
- Coupled to upstream POT updates from GLib source modules; changes in msgids require merge/update workflow (`msgmerge`, translator review).
- Runtime dependency is locale selection (`eu`) and installed MO file compiled from this PO.

**Integration role**
- Acts as the Basque localization layer for:
  - GIO/GDBus/network/socket/file APIs
  - CLI tools (`gio`, `gsettings`, `gresource`, `glib-compile-*`)
  - parsing/regex/URI/errors in core `glib/`
- Directly affects UX of terminal help, warnings, and failure diagnostics for Basque users.

**Risks**
- High placeholder integrity risk in `c-format` strings (order/type/count mismatch can break formatting at runtime).
- Plural/context accuracy risk (`msgid_plural`, `msgctxt`) if not kept aligned with Basque grammar needs.
- Translation consistency risk across very broad domains (filesystem, D-Bus, TLS, regex, schema tooling).
- Some entries visibly look typo-prone/inconsistent; these should be validated during QA rather than assumed correct.

**Study notes**
- For efficient review, segment by subsystem prefixes (`gdbus*`, `gfile*`, `gsocket*`, `gsettings-tool`, `glib-compile-schemas`, etc.).
- Prioritize checks on:
  - `c-format` and plural entries
  - security/credential/authentication messages
  - CLI usage/help blocks where argument tokens must stay exact.
- Obsolete `#~` messages provide migration history and can help trace upstream string churn.

