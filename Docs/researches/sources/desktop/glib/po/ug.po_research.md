# Research: sources/desktop/glib/po/ug.po

Source group: `group-009993-7c7c5a138e4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ug.po`

**Purpose**
- Uyghur (`ug`) gettext catalog for GLib/GIO/GObject-introspection user-facing strings (errors, CLI help, diagnostics, date/time/month names).
- Maps upstream English `msgid` strings to Uyghur `msgstr` translations used at runtime and in GLib utilities.

**Important symbols/configuration**
- PO header fields: `Project-Id-Version: glib`, `Language: ug`, `Plural-Forms: nplurals=1; plural=0;`, `POT-Creation-Date: 2025-10-02`, `PO-Revision-Date: 2025-10-21`.
- Uses gettext constructs:
  - `#, c-format` for printf-style placeholders (`%s`, `%d`, `%lu`, etc.).
  - `msgctxt` for disambiguated locale strings (e.g., `GDateTime`, month/weekday contexts).
  - `msgid_plural` + `msgstr[0]` (single plural form for Uyghur).
  - Obsolete history entries prefixed with `#~` retained for translator reference.

**Dependencies**
- Consumed by gettext toolchain (`msgfmt`, `xgettext`/POT updates) in build/release.
- Runtime dependency on GLib i18n path (`setlocale` + gettext domain `glib`) and installed locale catalogs.
- Content references symbols from many source units (`gio/*`, `glib/*`, `girepository/*`), but this file itself is data-only.

**Integration role**
- Central localization artifact for Uyghur in GLib’s `po/` workflow.
- Impacts CLI UX (`gio`, `gsettings`, `gdbus`, `gresource`, schema/resource compilers) and core runtime error messaging.
- Includes localization of date/time format tokens and unit labels, affecting formatted output behavior in locale `ug`.

**Risks**
- Placeholder integrity risk: mistranslated/reordered `%` specifiers can crash or misreport errors.
- Context/plural risk: incorrect `msgctxt` or plural handling can produce wrong strings in specific code paths.
- Encoding/bidi risk: file must remain valid UTF-8; Uyghur RTL text mixed with Latin tokens (e.g., `D-Bus`, `%s`, paths) can introduce display/readability issues.
- Drift risk: very large catalog may lag behind upstream POT changes; obsolete entries (`#~`) can mask update gaps during review.

**Study notes**
- Prioritize QA on `c-format` entries and D-Bus/CLI diagnostic strings (highest breakage impact).
- Track header dates to measure freshness against upstream POT.
- For review automation, run `msgfmt --check-format` and diff against new POT to catch placeholder/context regressions early.

