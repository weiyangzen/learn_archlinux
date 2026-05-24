# Research: sources/desktop/gtk/po/mn.po

Source group: `group-010681-e1723be2cd5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/mn.po`

### Purpose
Mongolian (`mn`) GNU gettext catalog for GTK/GDK UI strings, errors, CLI option help text, keyboard labels, printing dialogs, file chooser text, and module messages.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: mn`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2004-03-17`
  - `Language: mn`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard PO constructs:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`, `"paper size"`)
  - plural forms (`msgid_plural`, `msgstr[0/1]`)
  - flags like `#, c-format`, `#, fuzzy`
- Contains many untranslated entries (`msgstr ""`) and many fuzzy mappings.
- Contains a large obsolete history block (`#~ ...`) from older GTK/gdk-pixbuf strings.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GTK i18n build/install flow.
- Source references point to GTK/GDK/modules C files; catalog validity depends on matching template/msgids from those sources.

### Integration role
- Provides Mongolian localization at runtime when locale resolves to this domain/catalog.
- Affects visible UI text across core GTK components (dialogs, file chooser, print stack, input methods, error/status messages).
- `msgctxt` usage is important to disambiguate same English msgids in different UI contexts.

### Risks
- **Staleness risk:** template date (2010) and translation revision (2004) indicate likely drift from modern GTK msgids.
- **Coverage risk:** many empty/fuzzy entries cause fallback to English or questionable translations.
- **Formatting risk:** `c-format` and placeholder-bearing strings must preserve specifiers (`%s`, `%d`, `%1$s`), or runtime/user-facing issues occur.
- **Locale behavior risk:** plural rule and locale-specific format decisions (calendar digits, week start, units) may be outdated for current Mongolian expectations.
- **Maintenance noise:** very large obsolete section can obscure active translation quality during review.

### Study notes
- Prioritize QA on:
  - `#, fuzzy` entries
  - empty `msgstr`
  - all `c-format`/plural entries
  - high-visibility UI groups (file chooser, print dialogs, stock labels).
- Useful validation pass: `msgfmt --check` and translation coverage stats (translated/fuzzy/untranslated) before any update cycle.

