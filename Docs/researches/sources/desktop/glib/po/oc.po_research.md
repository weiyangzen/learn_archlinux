# Research: sources/desktop/glib/po/oc.po

Source group: `group-009970-b9194495dabe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/oc.po`

**Purpose**
- Occitan (`oc`) gettext catalog for GLib/GIO/GObject-introspection user-facing strings (errors, CLI help, diagnostics, date/time labels, units).
- Maps upstream English `msgid` text to Occitan `msgstr` for runtime localization.

**Important Symbols / Configuration**
- PO header metadata defines locale behavior and provenance:
  - `Language: oc`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `POT-Creation-Date: 2026-02-27`
  - `PO-Revision-Date: 2026-03-03`
  - `X-Project-Style: gnome`, `X-Generator: Poedit 3.8`
- Uses gettext constructs:
  - `msgid` / `msgstr`
  - plural forms via `msgid_plural` + `msgstr[0..]`
  - context-scoped entries via `msgctxt` (e.g., date/time/month names)
  - source references (`#: gio/...`, `glib/...`) for traceability
- Contains obsolete historical entries prefixed with `#~` (not active in normal builds).

**Dependencies**
- Gettext toolchain (`msgfmt`, PO parsing rules, format-string checks).
- Upstream GLib/GIO source string set (the referenced C files).
- GNOME localization workflow (translation updates from `.pot` templates).

**Integration Role**
- Feeds localization artifacts used by GLib-based apps/tools (`gio`, `gsettings`, `gresource`, D-Bus tooling, file/network/TLS error paths).
- Ensures CLI/help/error output appears in Occitan across broad platform paths (Unix/Windows-specific messages included).

**Risks**
- Format placeholder safety: many `%s/%d/%u/%lu` and multiline strings; any mismatch can break runtime formatting or fail `msgfmt --check-format`.
- Semantic drift risk in very large catalogs; spot-check suggests at least one likely polarity issue (`"%s not implemented"` translated as `"%s es implementada"`).
- Obsolete/fuzzy legacy content may confuse maintainers during manual edits, even if inactive.
- Terminology consistency risk across subsystems (D-Bus, filesystem, TLS, URI, regex).

**Study Notes**
- Prioritize QA on high-impact clusters:
  - D-Bus address/message validation
  - `gio` CLI command help/usage blocks
  - file operation errors and network/proxy/TLS paths
- Run strict gettext validation in CI for this file:
  - encoding, plural rules, placeholder parity
- Treat `#~` entries as reference only; active quality work should target non-obsolete entries first.

