# Research: sources/desktop/glib/po/tl.po

Source group: `group-009990-5c4f4456810a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/tl.po`

**Purpose**
- Tagalog (`tl`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, parser diagnostics, runtime messages).
- Maps English `msgid` strings from GLib sources to localized `msgstr` values.

**Important symbols / configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date` (`2011-09-04`), `PO-Revision-Date` (`2005-12-01`), `Language: tl`, UTF-8 encoding.
- Source references (`#:`) point to originating C files/lines (e.g., `glib/gbookmarkfile.c`, `gio/gdbus-tool.c`).
- Flags:
- `#, c-format` indicates printf-style placeholders must be preserved.
- `#, fuzzy` marks uncertain/stale translations needing review.
- Context-aware keys via `msgctxt` (e.g., date/time tokens, month/day names).
- Plural forms present via `msgid_plural` + `msgstr[0]/[1]`.
- Obsolete historical entries are retained as `#~`.

**Dependencies**
- GNU gettext tooling (`msgfmt`, PO workflow) for validation/compilation.
- GLib/GIO i18n call sites that emit these exact `msgid` strings.
- Locale selection/runtime environment (`LANG`/`LC_MESSAGES`) for activation.

**Integration role**
- Part of GLib localization assets shipped with desktop stack.
- Affects CLI output (`gsettings`, `gdbus-tool`, schema compiler), filesystem/network errors, parsing/conversion diagnostics across GLib/GIO APIs.

**Risks**
- Large untranslated surface (`msgstr ""`) causes mixed-language UX (Tagalog + English fallback).
- Many `fuzzy` entries may be semantically wrong if shipped unreviewed.
- Old translation revision date vs newer template implies drift and missing modern strings.
- `c-format` strings are sensitive: placeholder mismatch can break formatting at runtime.
- Missing/unclear plural rule declaration in header should be validated for correct plural behavior.

**Study notes**
- Run strict checks: `msgfmt --check --statistics` to quantify untranslated/fuzzy/format issues.
- Prioritize high-frequency/error-critical domains first (file I/O, GDBus, GSettings, sockets, parser errors).
- Resolve `fuzzy` entries intentionally, then remove fuzzy markers.
- Verify placeholder fidelity (`%s`, `%d`, `%lu`, order/escaping) before accepting edits.
- Normalize terminology across similar modules (file/stream/socket/process) to reduce inconsistency.

