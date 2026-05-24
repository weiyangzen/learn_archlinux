# Research: sources/desktop/glib/po/rw.po

Source group: `group-009978-67e2b9d208f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/rw.po`

- **Purpose**: Kinyarwanda (`rw`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, date/time names, protocol/file/network messages).
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version: glib 2.12`, `Language: rw`, UTF-8 encoding.
  - Source references (`#: ../glib/...`, `../gio/...`) map each message to GLib/GIO C files.
  - Many entries are marked `#, fuzzy`; many `msgstr ""` are untranslated.
  - Plural entries exist (`msgid_plural`) but `msgstr[0]/[1]` are often empty.
  - `msgctxt` is used for date/time context (`GDateTime`, month/week names).
- **Dependencies**:
  - GNU gettext PO tooling (`msgfmt`, merge/update flows).
  - GLib i18n plumbing (runtime lookup in textdomain for `rw` locale).
- **Integration role**:
  - Supplies localized strings when GLib/GIO APIs and tools emit diagnostics/help in Kinyarwanda.
  - Falls back to English for missing/unusable translations.
- **Risks**:
  - High incompleteness: many empty/fuzzy entries reduce localization coverage.
  - Placeholder safety risk (`%s`, `%d`, `%lu`) if translations are edited incorrectly.
  - Date/time locale quality is partial (some month abbreviations/full names missing).
  - Metadata age mismatch (old revision vs newer POT timestamp) suggests drift from source.
- **Study notes**:
  - Run `msgfmt --check --statistics` to quantify missing/fuzzy entries and format issues.
  - Prioritize non-fuzzy translations for high-frequency error paths (file I/O, D-Bus, sockets).
  - Verify plural handling policy for `rw` since plural header is not explicit here.

## `sources/desktop/glib/po/si.po`

- **Purpose**: Sinhala (`si`) gettext catalog for the same GLib/GIO message surface.
- **Important symbols/configuration**:
  - Header includes `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - UTF-8 PO with many translated strings, but still substantial untranslated/fuzzy content.
  - Uses `msgctxt` for date/time forms; includes localized AM/PM and weekday/month values (partially complete).
  - Includes many `c-format` strings with runtime placeholders.
- **Dependencies**:
  - Gettext PO/GMO toolchain and GLib locale loading.
  - Tight coupling to upstream `msgid` stability from GLib/GIO source files.
- **Integration role**:
  - Provides Sinhala localization for GLib/GIO runtime errors and command-line tooling (`gsettings`, `gdbus-tool`, etc.).
  - Mixed translated/untranslated state means partial Sinhala UX with English fallback.
- **Risks**:
  - Incomplete coverage (many empty `msgstr`, plural entries often blank).
  - Some translations appear inconsistent/typo-prone; potential readability/quality issues.
  - `fuzzy` entries can be outdated after upstream message changes.
  - Format-string correctness must be preserved to avoid runtime formatting errors.
- **Study notes**:
  - Validate with `msgfmt --check --statistics` and review all `fuzzy` entries first.
  - Audit placeholder fidelity (`%s/%d/%lu`, punctuation) and quote/escape correctness.
  - Compare with newer upstream Sinhala catalogs before updating to reduce manual drift.

