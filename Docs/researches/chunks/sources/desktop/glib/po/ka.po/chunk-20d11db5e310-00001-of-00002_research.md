## `sources/desktop/glib/po/ka.po` (chunk 1/2)

**Purpose**
- Georgian (`ka`) gettext catalog for GLib/GIO/GObject-introspection user-facing strings.
- Provides localized CLI help, runtime error messages, protocol/IO diagnostics, and date/time locale text.

**Important symbols/configuration**
- PO header defines translation metadata and behavior:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2026-03-09`
  - `PO-Revision-Date: 2026-03-11`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]`
  - `msgctxt` for disambiguated tokens (month/day/date formats)
  - `#, c-format` where `%s`, `%d`, `%u`, `%lu`, etc. must be preserved.
- Source references (`#: gio/...`, `glib/...`, `girepository/...`) map each string back to code locations.

**Dependencies**
- Depends on gettext tooling and GLib i18n plumbing consuming compiled `.mo` data.
- Coupled to upstream source strings from multiple modules: `gio`, `glib`, `girepository`, test utilities.
- Formatting/token correctness depends on C `printf`-style semantics and GVariant/D-Bus terminology consistency.

**Integration role**
- Central localization layer for Georgian across:
  - GIO command-line tools (`gio`, `gsettings`, `gdbus`, `gresource`)
  - Filesystem/network/socket/TLS error paths
  - Schema/resource compiler diagnostics
  - Locale-specific date/time/month/weekday labels used by GLib date formatting.

**Risks observed in this chunk**
- Placeholder integrity risk in `c-format` entries (reordering, omission, or punctuation changes can break runtime output).
- Terminology drift risk across technical domains (D-Bus, MIME, schema, TLS, socket) due to very high string volume.
- A few entries look suspicious for QA (example: placeholder label `"FILE"` translated as `"PROFILEID"`; likely typo/inconsistency).
- Chunk ends mid-entry (`gregex` message), so completeness cannot be validated from this partial view alone.

**Study notes**
- Prioritize automated checks: `msgfmt --check-format` and plural-form validation.
- Review high-risk clusters first: `gdbus*`, `gsettings*`, `glib-compile-*`, and `gregex` diagnostics.
- For manual review, focus on:
  - `%` specifier parity
  - quote/Unicode punctuation consistency
  - imperative CLI help phrasing consistency across related commands.
