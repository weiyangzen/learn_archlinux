# Research: sources/desktop/glib/po/ar.po

Source group: `group-009914-9450e118e4b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ar.po`

### Purpose
Arabic gettext catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics, date/time labels). It maps English `msgid` entries from many GLib/GIO source files to Arabic `msgstr`.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: glib.HEAD`
  - `POT-Creation-Date` / `PO-Revision-Date` both `2012-06-13`
  - `Language: ar`, `charset=UTF-8`, `X-Generator: Virtaal 0.7.0`
- Plural rules:
  - `Plural-Forms: nplurals=6; ...`
  - Pluralized entries use `msgid_plural` + `msgstr[0..5]`.
- Contextual variants:
  - `msgctxt` used (for example `GDateTime`, month/weekday contexts).
- Source linkage:
  - `#:` references tie each message to specific GLib/GIO C files and line numbers.
- Flags and lifecycle markers:
  - `#, c-format` for printf-style placeholder validation.
  - `#, fuzzy` and `#~` for tentative/obsolete translations.

### Dependencies
- GNU gettext PO workflow (`msgfmt`, checks for format/plural correctness).
- GLib/GIO i18n extraction/update flow that produced these `msgid`s.
- Runtime locale selection environment (`LANG/LC_MESSAGES`) for Arabic message display.

### Integration role
- Acts as the Arabic localization source for GLib/GIO and related utilities (`gsettings`, `gresource`, `gdbus-tool`, file/network/regex/parser error surfaces).
- Build systems compile this PO into binary catalogs consumed at runtime by gettext-based lookup.

### Risks
- Many entries are still untranslated (`msgstr ""`), causing English fallback and inconsistent UX.
- High chance of placeholder/plural regressions in `c-format`/plural entries if not validated.
- Stale revision date (2012) suggests mismatch with newer upstream strings/terminology.
- Mixed translation quality and wording consistency issues across technical terms (stream/seek/truncate, bus/proxy/socket).
- RTL punctuation/spacing artifacts appear in places and may affect readability.

### Study notes
- Prioritize auditing untranslated and fuzzy entries, especially high-frequency error paths.
- Run strict PO validation (`msgfmt --check --check-format`) before packaging.
- Review pluralized diagnostics and `msgctxt` duplicates (date/time month/day variants) for consistency.
- Standardize key technical vocabulary across GLib/GIO subsystems.
- Track obsolete `#~` entries separately to understand upstream string churn without reintroducing dead strings.

