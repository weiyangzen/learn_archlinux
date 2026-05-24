# Research: sources/desktop/glib/po/gu.po

Source group: `group-009942-d5f8d1511706`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/gu.po`

- **Purpose:** Gujarati (`gu`) gettext catalog for GLib/GIO user-facing strings (CLI help, runtime errors, D-Bus/network/filesystem/regex messages, date/time names, etc.).
- **Scope clues:** Source references (`#: ../gio/...`, `../glib/...`) show this PO covers many subsystems, not just one module.
- **Metadata highlights:** `POT-Creation-Date: 2014-12-10`, `PO-Revision-Date: 2014-12-11`, `Language: gu`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
- **Important i18n symbols/config:**
- `msgid` / `msgstr` pairs are core translation mappings.
- `msgid_plural` + `msgstr[0|1]` implement Gujarati plural handling.
- `msgctxt` disambiguates identical English strings in different contexts.
- `#, c-format` marks format-string-sensitive entries with `%s`, `%d`, `%u`, etc.
- `#~` entries are obsolete translations retained for history; typically ignored by compilation.
- **Dependencies:** GNU gettext toolchain semantics (PO parsing/plural rules/format checks) and GLib’s gettext runtime lookup by message id/context.
- **Integration role:** Built into locale assets consumed at runtime so GLib/GIO tools and errors appear in Gujarati when locale selects `gu`.
- **Risks:**
- Placeholder integrity risk in `c-format` messages if `%` specifiers diverge from source.
- Staleness risk: catalog dates indicate an old snapshot (2014-era), so newer upstream strings may be untranslated elsewhere.
- Metadata inconsistency risk: `Language-Team: American English` conflicts with Gujarati locale and suggests header hygiene issues.
- Quality consistency risk from very broad technical vocabulary (D-Bus, sockets, schemas, regex) and mixed transliteration/translation style.
- **Study notes:**
- Prioritize validation of `c-format` entries and plural entries (`msgfmt --check-format` / plural sanity).
- Review high-impact operational strings first (filesystem/network/security/auth messages) because mistranslation can mislead debugging.
- Treat `#~` blocks as migration history, not active coverage.

