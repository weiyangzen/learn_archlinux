# Research: sources/desktop/glib/po/meson.build

Source group: `group-009959-ec76adedb043`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/mai.po`
- Purpose: Maithili (`Language: mai`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, date/time labels, D-Bus/socket/file I/O messages).
- Important symbols/config:
  - PO header fields define metadata and behavior: `Project-Id-Version`, `POT-Creation-Date`, `Language-Team`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Uses `msgctxt` for context-sensitive strings (for example `GDateTime`, month/weekday names).
  - Uses plural entries (`msgid`/`msgid_plural` with `msgstr[0..]`), and `#, c-format` for printf-style placeholders.
  - Contains `#, fuzzy` markers and many empty `msgstr` entries.
- Dependencies:
  - GNU gettext toolchain (`msgfmt`, PO parsing rules).
  - GLib/GIO source string keys referenced by file/line comments (e.g., `../glib/gbookmarkfile.c`, `../gio/*`).
- Integration role:
  - Loaded at runtime under GLib gettext domain (`glib20`) when locale resolves to Maithili.
  - Provides localized diagnostics and command help across core GLib and GIO APIs/tools.
- Risks:
  - Incomplete localization coverage (empty translations, untranslated English strings) causes mixed-language UI.
  - `fuzzy` entries may be outdated or semantically wrong if shipped without review.
  - Placeholder or plural-form mismatches would cause formatting/runtime i18n defects (needs validation with `msgfmt --check`).
  - Metadata is old (POT date 2011), so catalog likely lags newer upstream strings.
- Study notes:
  - High concentration of low-level system/error strings indicates this file is core infra-facing, not app-specific UX.
  - Good candidate for i18n QA sweep: clear fuzzy flags, fill empty `msgstr`, verify `%s/%d/%lu` placeholder fidelity.

## `sources/desktop/glib/po/meson.build`
- Purpose: Meson build glue for PO handling in GLib’s `po/` directory.
- Important symbols/config:
  - `i18n = import('i18n')`.
  - `i18n.gettext('glib20', preset: 'glib')` sets gettext domain and GLib preset behavior.
  - `install_data('Makefile.in.in', install_dir : glib_pkgdatadir / 'gettext' / 'po', install_tag : 'devel')`.
- Dependencies:
  - Meson’s built-in `i18n` module.
  - External gettext tooling invoked via Meson i18n integration.
  - `glib_pkgdatadir` defined in higher-level Meson files.
- Integration role:
  - Enables translation extraction/compile/install workflow for all `.po` catalogs in this subtree.
  - Installs gettext helper template (`Makefile.in.in`) as developer-facing data.
- Risks:
  - If `glib_pkgdatadir` or gettext tooling is misconfigured, catalogs may build but not install/use correctly.
  - Domain name drift (`glib20`) would break runtime lookup of translations.
- Study notes:
  - Minimal file, but central switchpoint tying catalogs to build/install pipeline.

## `sources/desktop/glib/po/mg.po`
- Purpose: Malagasy (`Language: mg`) gettext catalog for GLib/GIO messages, parallel in scope to `mai.po`.
- Important symbols/config:
  - Standard PO header present, but very old revision (`PO-Revision-Date: 2007-03-03`), `charset=utf-8`.
  - Contains `msgctxt`, plural forms, and many `#, c-format` entries.
  - Large number of untranslated/empty/fuzzy entries in newer GLib/GIO areas (notably D-Bus, socket, settings tooling).
- Dependencies:
  - Same gettext + GLib/GIO string catalog dependency chain as other locale files.
  - Depends on stable `msgid` keys from upstream GLib sources.
- Integration role:
  - Runtime localization for Malagasy when `glib20` domain is resolved under `mg` locale.
  - Affects broad platform-facing text: parsing errors, filesystem/network failures, command usage.
- Risks:
  - Significant partial translation likely yields inconsistent mixed English/Malagasy output.
  - Old catalog age increases risk of semantic drift after msgid evolution.
  - Fuzzy strings may mask subtle meaning regressions in technical error messages.
- Study notes:
  - Translation completeness appears uneven: older core strings translated, many newer subsystem strings left blank.
  - Prioritize coverage for frequently surfaced operational messages (file, network, D-Bus, gsettings) before long-tail diagnostics.

