# Research: sources/arch-packaging/aurweb/po/ca.po

## Purpose
Primary Catalan (`ca`) gettext translation catalog for AURweb. Unlike locale variants in this group, this file contains substantial real translations and is likely the active Catalan localization source.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Ícar <icar.nin@gmail.com>, 2021`
- Translator provenance comments include multiple contributors across years.
- Catalog statistics:
  - 526 message entries
  - 295 translated, 231 untranslated
  - 5 plural entries, plural translations currently empty
  - 0 fuzzy, 0 obsolete
- Most referenced source contexts:
  - `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, `template/pkg_search_form.php`

## Dependencies
- GNU gettext-based extraction/compile pipeline.
- Tight dependency on msgid stability and source callsites in PHP/Python/Jinja surfaces.
- Operational dependency on translators keeping parity with `aurweb.pot` updates.

## Integration Role
Provides partial but meaningful Catalan UI coverage for AURweb, including many common package and account interface strings. It reduces fallback-to-English compared with `ca_ES.po`.

## Risks
- Incomplete catalog (231 untranslated entries) creates mixed-language UX.
- Plural messages all empty, which can cause pluralized strings to fall back unexpectedly.
- Metadata inconsistency: old `PO-Revision-Date` with newer human translator note may confuse automation that trusts header dates.

## Study Notes
- This file is the only one in this group with substantial translated content.
- Presence of both legacy (`template/*`, `html/*`) and newer (`templates/*`, Python routers) references indicates broad functional scope and cross-generation source coverage.
