# Research: sources/desktop/glib/po/en_GB.po

Source group: `group-009931-7c63ac57817d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/en_GB.po`

**Purpose**
- British English (`en_GB`) gettext catalog for GLib/GIO/GObject-introspection user-facing strings.
- Localizes CLI help text, runtime errors, parser diagnostics, networking/socket messages, D-Bus messages, filesystem/tooling messages, and date/time locale strings.

**Important symbols/configuration**
- PO header metadata defines catalog identity and workflow:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2026-03-03`
  - `PO-Revision-Date: 2026-03-09`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - GNOME DL fields (`X-DL-*`) and translator ownership.
- Uses standard gettext structures:
  - `msgid`/`msgstr`
  - plural pairs (`msgid_plural`, `msgstr[0/1]`)
  - context-specific entries via `msgctxt` (notably `GDateTime`, month/day names, size-format contexts).
- Format-sensitive entries marked `#, c-format` with `%s/%d/%u/...` placeholders and escaped newlines.

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- String source refs map to many GLib components (`gio/*`, `glib/*`, `girepository/*`), so this catalog depends on upstream source message stability.
- GNOME translation workflow conventions (style + metadata fields).

**Integration role**
- Provides localized output for:
  - GLib/GIO libraries at runtime (errors/warnings).
  - Command-line tools (`gio`, `gdbus`, `gsettings`, `gresource`, `glib-compile-*`, GI compiler/decompiler/inspector).
- Acts as the bridge between core C code `msgid`s and end-user-visible English (UK) phrasing/spelling.

**Risks**
- Placeholder mismatch risk in `c-format` strings (ordering/type/plural handling must stay exact).
- Drift risk when `POT` updates add/change/remove `msgid`s across many subsystems.
- Consistency risk in terminology (e.g., “trash” vs “wastebasket”), punctuation, and UK spellings.
- High-volume file: easy to miss subtle breakages in multiline usage/help text and parser diagnostics.

**Study notes**
- Treat this as a high-impact UX surface: many critical failure paths map here.
- For review/maintenance, prioritize:
  1. `c-format` and plural entries.
  2. CLI usage/help blocks with embedded newlines.
  3. `msgctxt` date/time and unit-format strings.
- Useful pattern: cluster checks by subsystem (`gdbus*`, `gfile*`, `gsettings-tool*`, `glib-compile-*`) rather than scanning purely linearly.

