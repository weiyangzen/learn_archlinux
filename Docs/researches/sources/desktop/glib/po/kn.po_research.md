# Research: sources/desktop/glib/po/kn.po

Source group: `group-009954-84c830d1fb7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/kn.po`

### Purpose
Kannada (`kn`) gettext PO catalog for GLib/GIO user-facing strings (CLI help, runtime errors, validation errors, date/time/month/day labels, etc.). It maps English `msgid` strings from GLib sources to Kannada `msgstr` translations.

### Important symbols / configuration
- PO header metadata defines localization behavior:
  - `Language: kn`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date` / `PO-Revision-Date` (both 2014-12-12)
- Uses standard gettext structures:
  - `msgid` / `msgstr`
  - plural entries via `msgid_plural` + `msgstr[0|1]`
  - contextual translations via `msgctxt` (for date/time/month/day variants)
  - source references `#:` pointing to GLib/GIO C files and line numbers
  - obsolete entries marked with `#~`

### Dependencies
- Gettext tooling and PO/MO compilation flow.
- Upstream GLib/GIO message extraction (`xgettext`/GNOME i18n pipeline).
- Runtime consumers: GLib/GIO programs invoking translated diagnostics and help text.

### Integration role
- Part of GNOME/GLib internationalization layer.
- Provides localized CLI UX for tools like `gapplication`, `gdbus`, `gsettings`, `gresource`, and many core GLib error paths.
- Ensures Kannada output for both developer-facing and end-user-facing runtime messages.

### Risks
- **Age/staleness risk:** revision is from 2014; likely missing newer GLib strings.
- **Placeholder safety:** many `%s`, `%d`, `%u`, `%lu`, `%c` format strings; any mismatch can break runtime formatting or produce incorrect output.
- **Terminology consistency:** large cross-module vocabulary (D-Bus, sockets, schemas, TLS) may drift in quality/consistency.
- **Plural/context correctness:** plural rules and `msgctxt` variants must remain aligned with source semantics.
- **Fuzzy/obsolete handling:** obsolete (`#~`) entries can mislead manual maintenance if reused incorrectly.

### Study notes
- This file is data-only (no executable logic) but high-impact for UX quality.
- Best review strategy:
  1. Validate with `msgfmt --check-format` for placeholder correctness.
  2. Diff against latest upstream POT to identify untranslated/new/changed strings.
  3. Spot-check high-frequency paths (CLI usage, common errors, date/time formats).
  4. Review domain terminology consistency (D-Bus, filesystem, networking, regex errors).

