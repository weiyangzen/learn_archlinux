# Research: sources/desktop/glib/po/fa.po

Source group: `group-009936-b8df8d690d04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/fa.po`

### Purpose
Persian (`fa`) gettext catalog for GLib/GIO/GIRepository user-facing strings: CLI help, runtime errors, protocol/IO diagnostics, schema/resource compiler messages, date/time and unit localization.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: glib HEAD`
  - `POT-Creation-Date: 2025-09-04`
  - `PO-Revision-Date: 2025-09-04`
  - `Language: fa`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n==0 || n==1);`
  - `X-Generator: Poedit 3.7`
- Uses `msgctxt` for context-sensitive terms (notably `GDateTime`, month/day names, size formatting).
- Extensive `c-format` entries with placeholders (`%s`, `%d`, `%u`, `%lu`, etc.), including pluralized `msgid_plural` blocks.
- Contains active entries plus obsolete historical entries (`#~ ...`) at the end.

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and GLib i18n integration.
- Source string producers across `gio/`, `glib/`, and `girepository/` modules.
- Runtime locale environment and message domain loading for `fa`.

### Integration role
- Build/install-time localization asset; compiled into `.mo`.
- At runtime, GLib tools/libraries resolve these translations when locale is Persian.
- Impacts UX in command-line tools (`gio`, `gsettings`, `gdbus`, resource/schema compilers) and error/reporting paths.

### Risks
- Format-string drift risk: any placeholder mismatch can cause runtime formatting errors.
- Terminology consistency risk across very broad domains (D-Bus, sockets, filesystems, TLS, regex, schema tooling).
- BiDi/invisible character risk (isolation marks used in date/time strings): easy to regress in editors/diffs.
- Plural-rule correctness is critical; wrong rule yields grammatically incorrect plural selection.
- Some translations appear awkward/inconsistent; user comprehension risk in diagnostics.
- Large monolithic catalog increases merge-conflict and regression probability.

### Study notes
- Validate with `msgfmt --check --check-format` and review warnings first.
- Audit `c-format` and plural entries before linguistic edits.
- Pay special attention to `msgctxt`-scoped date/time and unit strings; they are behaviorally sensitive.
- Treat obsolete (`#~`) entries as reference only; they do not ship unless revived.

