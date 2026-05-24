# Research: sources/desktop/glib/po/ru.po

Source group: `group-009977-98ba8e2775ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/ru.po`

**Purpose**
- Russian gettext catalog for GLib/GIO/GIRepository user-facing strings (CLI help, runtime errors, protocol/parser diagnostics, file/network/socket/TLS messages).
- Maps `msgid` (source English) to `msgstr` (Russian) for localization at runtime/build tools.

**Important symbols / configuration**
- PO header defines localization behavior and provenance:
  - `Project-Id-Version: ru`
  - `POT-Creation-Date: 2026-03-09`
  - `PO-Revision-Date: 2026-03-26`
  - `Plural-Forms: nplurals=3; ...` (Russian plural rules)
  - `Language: ru`, `Content-Type: UTF-8`
- Uses standard gettext constructs:
  - `msgctxt` for contextual disambiguation (e.g., date/time/month forms)
  - `msgid_plural` + `msgstr[0..2]` for Russian plural variants
  - Source references (`#: gio/...`, `glib/...`) tie entries to code locations.
- Contains obsolete historical entries prefixed with `#~` for removed/changed upstream strings.

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and GLib i18n integration.
- Runtime locale selection and translation domain loading in GLib/GIO apps/tools.
- Strong coupling to upstream source strings and format specifiers (`%s`, `%d`, `%u`, `%lu`, etc.).

**Integration role**
- Feeds translations for:
  - GLib/GIO command-line tools (`gio`, `gdbus`, `gsettings`, `gresource`, schema/resource compilers).
  - Core library error/reporting paths (I/O, URI/UTF parsing, D-Bus, sockets, regex, key files, spawn/process, filesystem ops).
- Ensures Russian UX consistency across both developer tooling and runtime diagnostics.

**Risks**
- Placeholder mismatch risk (`%` specifiers/order/count) can cause runtime formatting issues.
- Plural/context correctness is critical; mistakes in `msgctxt` or `msgid_plural` mapping degrade semantics.
- Translation drift when upstream strings change (stale or obsolete `#~` entries indicate churn).
- Terminology inconsistency across modules (e.g., “mount/volume/drive”, “schema/key/path”) can confuse users.

**Study notes**
- Prioritize QA on entries with `c-format`, plural forms, and protocol/CLI syntax snippets.
- Compare high-churn areas (`gdbus*`, `gsettings-tool`, `glib-compile-schemas`, `gregex`, `gfile`) against current POT during updates.
- Use automated checks (`msgfmt --check`) plus spot linguistic review for context-sensitive date/time and technical terms.

