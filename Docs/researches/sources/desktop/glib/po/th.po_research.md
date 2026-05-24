# Research: sources/desktop/glib/po/th.po

Source group: `group-009989-51117c294117`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/th.po`

### Purpose
Thai (`th`) gettext catalog for GLib/GIO user-facing strings (CLI help, runtime errors, diagnostics, date/time names). It localizes `msgid` (English source) to `msgstr` (Thai) for this GLib snapshot (`Project-Id-Version: glib 2.35.9`).

### Important symbols / configuration
- PO header metadata:
  - `Language: th`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Thai has single plural form in this catalog)
  - Revision/translator metadata (last updated in 2016)
- Entry structure:
  - `#: ...` source references into `gio/` and `glib/` C files
  - `#, c-format` marks format-string-sensitive entries (`%s`, `%d`, etc.)
  - `msgctxt` used for disambiguation (e.g., month/day context variants)
  - `msgid_plural` with `msgstr[0]` for pluralized messages
- Obsolete history at end (`#~ msgid`) indicates removed/legacy strings retained as comments.

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and GLib i18n build flow.
- Runtime locale loading via GLib/desktop environment locale settings.
- Tight coupling to upstream POT/template string set for matching keys.

### Integration role
- Supplies Thai UX text across many GLib subsystems:
  - GIO tools (`gio`, `gsettings`, `gdbus`, `gresource`)
  - Filesystem/network/socket/proxy errors
  - Markup/regex/parsing diagnostics
- Acts as data-only localization input; no executable logic, but directly affects user-visible behavior and supportability.

### Risks
- **Staleness risk**: metadata shows 2016 revision; newer upstream strings may be missing or semantically drifted.
- **Format-string safety**: mistranslated/altered `%` placeholders can cause runtime formatting issues.
- **Terminology consistency**: mixed technical terms (D-Bus, schema, stream, URI) can diverge over time.
- **Plural/context correctness**: wrong `msgctxt` or plural handling can produce awkward/incorrect UI text.

### Study notes
- Validate catalog with strict checks (`msgfmt --check --check-format`).
- Audit `c-format` entries first (highest correctness impact).
- Compare against current upstream POT to identify untranslated/new/fuzzy gaps.
- Review Thai consistency for core technical vocabulary across GIO CLI/help and error domains.

