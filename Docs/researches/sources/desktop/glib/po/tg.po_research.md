# Research: sources/desktop/glib/po/tg.po

Source group: `group-009988-b483a7b79c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/tg.po`

**Purpose**
- Tajik (`tg`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help text, date/time/month/day names, diagnostics).
- Maps `msgid` (English source) to `msgstr` (Tajik translation) for runtime localization.

**Important symbols/configuration**
- Header metadata defines locale behavior: `Language: tg`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=1; plural=0;`.
- Uses gettext markers heavily: `msgctxt` (context-sensitive translations), `c-format` (printf-style placeholders), `fuzzy` (needs translator review), and plural entries (`msgid_plural`/`msgstr[...]`).
- Source references (`#:`) point into many GLib/GIO files, showing this catalog spans broad subsystems (streams, D-Bus, sockets, files, gsettings, regex, spawn, etc.).

**Dependencies**
- GNU gettext PO toolchain (`msgfmt`, merge/update flow from POT templates).
- GLib/GIO i18n integration (`_()`/gettext lookups) and build/install locale packaging.
- Correct format-placeholder handling in translated `c-format` strings.

**Integration role**
- Acts as one locale artifact in GLib’s translation set; consumed at runtime when locale is Tajik.
- Supports both library error messages and command-line tool UX (`gdbus`, `gsettings`, `gresource`, schema/resource compilers).

**Risks**
- Large number of empty `msgstr ""` entries indicates incomplete localization; users will see fallback English for many paths.
- Multiple `#, fuzzy` entries may be outdated or uncertain translations.
- Catalog is old (2013 metadata), so source-string drift is likely.
- Plural area needs validation: header says single plural form, but file includes entries with multiple `msgstr[n]` in places; this can cause consistency/check issues.
- Some visible translations appear semantically questionable in context (needs linguistic QA).

**Study notes**
- Run strict checks (`msgfmt --check --check-format`) to catch format/plural issues.
- Prioritize completing high-frequency/error-path strings first (I/O, file ops, network, D-Bus).
- Review all `fuzzy` and empty entries before release; validate contextual entries (`msgctxt`) separately.
- Re-sync against current POT to remove stale entries and pick up new strings.

