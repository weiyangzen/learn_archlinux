# Research: sources/desktop/glib/po/bg.po

Source group: `group-009919-728d053bb294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/bg.po`

### Purpose
- Bulgarian gettext catalog for GLib/GIO: translates runtime errors, diagnostics, and CLI help text across core libraries and tools.
- Covers both developer-facing and end-user-facing strings (I/O, D-Bus, sockets, GSettings, resource tooling, regex/parser errors, date/time locale names).

### Important symbols/configuration
- Standard PO structure: `msgid` (source), `msgstr` (Bulgarian), source refs (`#:`), plural handling (`msgid_plural` + `msgstr[0/1]`), context disambiguation (`msgctxt`).
- Header metadata indicates active maintenance and sync point:
  - `Project-Id-Version: glib main`
  - `POT-Creation-Date: 2026-02-27`
  - `PO-Revision-Date: 2026-02-27`
  - `Language: bg`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
- Locale data is embedded here too (month/day names, AM/PM, date/time format strings).

### Dependencies
- Depends on gettext toolchain and PO/MO compilation flow.
- Bound to GLib/GIO source keys from many modules (`gio/*`, `glib/*`, `girepository/*`); msgid stability is critical for lookup.
- Requires format-specifier parity with C strings (`%s`, `%d`, `%u`, `%lu`, `%.*s`, etc.).

### Integration role
- Feeds Bulgarian localization for:
  - Library error surfaces (file, stream, network, TLS, D-Bus, parsing/conversion failures).
  - CLI utilities (`gio`, `gsettings`, `gresource`, `glib-compile-*`, GI compiler/decompiler/inspector).
- Acts as a cross-cutting UX layer: same catalog affects desktop apps, command-line workflows, and low-level diagnostics.

### Risks
- Placeholder/order mismatches can break formatting or produce misleading errors.
- Terminology consistency risk across very broad domains (networking, security, filesystems, XML/regex, IPC).
- Observed quality anomalies worth review:
  - Mixed/duplicated English+Bulgarian block in `gio-tool-list` help text.
  - Some likely typo/wording inconsistencies (e.g., spelling variants, occasional semantic mismatch like “receiving” vs “sending” in translated socket errors).
- High churn upstream means msgid drift can silently degrade coverage if not continuously synced.

### Study notes
- Best reviewed in subsystem slices: D-Bus, file I/O, network/proxy, TLS, CLI help, schema/resource compilers, GLib parsers.
- Prioritize validation passes for:
  - `c-format` entries and plural entries.
  - Command help blocks (multi-line usage text is easy to corrupt).
  - Contextual pairs where opposite actions exist (send/receive, mount/unmount, read/write).

