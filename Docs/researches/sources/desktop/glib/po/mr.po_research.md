# Research: sources/desktop/glib/po/mr.po

Source group: `group-009963-dbece98e0ad8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/mr.po`

**Purpose**
- Marathi (`mr`) gettext catalog for GLib/GIO user-facing strings: CLI help text, runtime errors, diagnostics, and date/time locale strings.
- Maps English `msgid` entries from many GLib/GIO source files to Marathi `msgstr`.

**Important symbols / configuration**
- PO header metadata defines locale behavior:
  - `Language: mr`, `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2014-09-12`, `PO-Revision-Date: 2014-09-12`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` with indexed `msgstr[0]`, `msgstr[1]`
  - `msgctxt` for disambiguation (months/weekdays variants, `GDateTime`)
  - `#, c-format` flags for printf-style placeholders that must stay structurally compatible.
- Contains obsolete historical translations (`#~ ...`) and at least one `#, fuzzy`-marked obsolete entry.

**Dependencies**
- Upstream msgids originate from GLib/GIO C sources (e.g., `gio/gdbus*.c`, `glib/gregex.c`, `gio/gsettings-tool.c`).
- Built/validated by gettext toolchain (`msgfmt`/PO processing) as part of i18n/l10n pipeline.

**Integration role**
- At runtime, when locale is Marathi, GLib/GIO tools and libraries use these translations for:
  - command usage/help text (`gsettings`, `gdbus`, `gresource`, etc.)
  - structured error messages and protocol/network/filesystem diagnostics
  - localized time/date labels and month/day names.
- This file is part of desktop UX quality for Marathi users; not executable logic, but directly affects comprehensibility and supportability.

**Risks**
- Staleness risk: metadata dates indicate an old snapshot; newer msgids may be untranslated elsewhere.
- Format-string integrity risk: `%s`, `%d`, positional formats (`%1$s`) and escapes must remain exact.
- Localization quality risk visible in sample: potential semantic inaccuracies/typos (e.g., duplicated weekday translation for Tuesday/Wednesday), which can degrade UX.
- Obsolete/fuzzy remnants can hide maintenance debt if not periodically cleaned/merged.

**Study notes**
- Good file for tracing GLib/GIO feature surface quickly: each `#:` reference shows where user-facing behavior exists.
- Prioritize auditing entries with `c-format`, plural forms, and `msgctxt` first; these are highest-impact for correctness.

