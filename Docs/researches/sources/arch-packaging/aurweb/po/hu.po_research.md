# Research: sources/arch-packaging/aurweb/po/hu.po

## Purpose
Hungarian (`hu`) GNU gettext catalog for `aurweb` UI/server messages. It localizes strings referenced from legacy PHP endpoints (`html/*.php`, `lib/*.inc.php`) and newer Python/Jinja surfaces (`aurweb/*.py`, `templates/*.html`).

## Important Symbols And Config
- PO header:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translator metadata is populated (`Last-Translator: PB, 2020` plus multiple historical contributors).
- Uses standard gettext entry primitives:
  - `msgid`/`msgstr`
  - plural entries via `msgid_plural` + indexed `msgstr[n]`.
- Frequent `#, php-format` flags indicate runtime format placeholders (`%s`, `%d`) must be preserved in translation text.

## Dependencies
- Consumed by gettext tooling/runtime in aurweb build/deploy path.
- Validated by GNU gettext tooling (`msgfmt`), with no syntax errors observed.
- Tied to source references in:
  - PHP pages/components (`html/*`, `template/*`, `lib/*`)
  - Python + Jinja templates (`aurweb/*`, `templates/*`).

## Integration Role
Primary Hungarian localization artifact. It bridges mixed-stack aurweb codepaths, so users see localized labels, notifications, action confirmations, and errors across account/package/request workflows.

## Risks
- Partial coverage: file is substantially translated but not complete.
- Newer template-era strings near the file tail remain untranslated, causing UI fallback to English in mixed screens.
- Placeholder-sensitive strings (`php-format`) are high-risk for regressions if placeholders are reordered/dropped in future edits.
- Contains a suspicious source reference typo in comments (`templaets/...`), likely inherited from extraction context and worth upstream cleanup.

## Study Notes
- Size/shape: 2379 lines, UTF-8 gettext text catalog.
- Catalog scale: 526 messages total (`msgfmt --statistics`: 477 translated, 49 untranslated).
- Structural scan: 5 plural message groups; 0 fuzzy-marked entries; no obsolete `#~` blocks detected.
- Translation maturity is highest of this group and appears actively maintained historically compared with `id_ID`/`is`.
