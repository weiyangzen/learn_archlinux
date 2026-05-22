# Research: sources/arch-packaging/aurweb/po/pl.po

## Purpose
Polish gettext catalog (`pl`) for `aurweb` UI and messaging, spanning end-user package workflows plus moderation and account operations.

## Important symbols/config
- File type: GNU gettext PO.
- Header config:
  - `Project-Id-Version: aurweb`
  - `Language: pl`
  - `Plural-Forms: nplurals=4; ...` (complex Slavic plural logic)
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: Piotr Strębski <strebski@gmail.com>, 2017-2018,2022`
- Structure/volume:
  - ~527 translation entries.
  - 5 pluralized msgids.
  - `msgctxt`: none.
  - `msgfmt --statistics`: `430 translated`, `96 untranslated`.

## Dependencies
- Requires gettext runtime honoring 4-form plural rules for correct numeric inflection.
- References span `lib/pkgbasefuncs.inc.php`, `lib/acctfuncs.inc.php`, `html/home.php`, templates, and `scripts/notify.py`.
- Tight coupling to placeholder formatting and plural index correctness (`msgstr[0..3]`) for pluralized entries.

## Integration role
Primary Polish localization catalog; provides substantial, but incomplete, translated coverage for major aurweb user paths.

## Risks
- 96 untranslated entries produce noticeable English fallback, especially in policy/help and request process descriptions.
- Complex plural formula raises maintenance risk if translators/editors accidentally mis-map plural forms.
- As with peers, stale header revision date can confuse freshness auditing.

## Study notes
- Coverage is materially better than `nb_NO` but clearly below `nl`.
- Untranslated set includes several long explanatory strings from `html/home.php`, suggesting documentation/policy text lags behind core UI labels.
- Plural handling is the most language-specific technical concern in this file; review tooling should validate all plural entries after updates.
