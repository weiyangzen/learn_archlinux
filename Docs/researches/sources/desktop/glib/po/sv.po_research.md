# Research: sources/desktop/glib/po/sv.po

Source group: `group-009985-f31a0c71e262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/sv.po`

**Purpose**
- Swedish (`sv`) gettext catalog for GLib/GIO/GObject ecosystem user-facing strings: CLI help, diagnostics, runtime errors, parser/network/filesystem/TLS/D-Bus messages.
- Maps upstream English `msgid` to Swedish `msgstr`, including plural forms and context (`msgctxt`) for locale-sensitive date/time and units.

**Important symbols / configuration**
- Header metadata defines translation behavior and lifecycle:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2026-02-27`
  - `PO-Revision-Date: 2026-02-27`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.8`
- Contains key gettext constructs:
  - Singular/plural pairs via `msgid` + `msgid_plural` + `msgstr[0..]`
  - Contextual translations via `msgctxt` (notably `GDateTime`, month/day forms, size formatting)
  - Source references (`#: gio/...`, `glib/...`) linking entries to C source call sites.

**Dependencies**
- Consumed by gettext tooling (`msgfmt`, intltool/meson i18n pipeline) and GLib’s runtime localization.
- Semantically coupled to upstream source strings in `gio/`, `glib/`, `girepository/` and CLI tools (`gsettings`, `gio`, `gdbus`, `gresource`, schema/resource compilers).

**Integration role**
- Provides localized UX across:
  - Core APIs (I/O streams, sockets, charset conversion, URI parsing, regex, key files, spawn/process)
  - Desktop/service tooling (`gio` subcommands, `gapplication-tool`, `gdbus-tool`, `gsettings-tool`)
  - Platform-conditional code paths (Unix/Windows/TLS/proxy/network monitor)
- Affects both end-user command output and developer/operator troubleshooting messages.

**Risks**
- Drift risk when upstream `msgid` changes: stale/fuzzy translations can reduce coverage or produce fallback English.
- High-impact ambiguity risk in error strings: mistranslating security/network/authentication wording can mislead debugging.
- Plural/context correctness risk:
  - Swedish plural rule is simple, but incorrect `msgstr[n]` indexing still breaks grammar.
  - `msgctxt` collisions or omission can produce wrong month/case forms.
- Format-string safety risk: placeholders (`%s`, `%d`, `%lu`, `%.*s`) must remain structurally compatible.

**Study notes**
- Prioritize review of entries with:
  - `c-format` placeholders and multi-line diagnostics.
  - Security/auth/authz/TLS/proxy/D-Bus messages.
  - Date/time and size formatting contexts (`GDateTime`, `format-size`).
- The trailing `#~` obsolete block is historical context; not active at runtime but useful for regression tracking during upstream string churn.
- This file is localization data, not logic; behavior changes come from source, while this file controls Swedish presentation fidelity.

