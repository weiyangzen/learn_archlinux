# Research: sources/arch-packaging/aurweb/po/zh.po

## Purpose
Generic Chinese GNU gettext catalog (`Language: zh`) for `aurweb` strings. It serves as a locale catalog target tied to Transifex but currently behaves as an untranslated baseline.

## Important symbols/config
- Header:
  - `Project-Id-Version: aurweb`
  - `Language: zh`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder)
- Catalog structure:
  - ~526 message entries (plus header)
  - `#, php-format`: 66
  - `msgid_plural`: 5
  - `msgctxt`: none
  - Obsolete `#~`: none

## Dependencies
- Used by gettext/i18n loading in `aurweb`.
- Depends on message key stability from referenced PHP/templates/libs/scripts.
- Same reference spread as sibling locales: 73 unique targets; heavy linkage to account/package/search and notification components.

## Integration role
Intended to provide Chinese localization at a generic `zh` locale level; in practice it currently falls back to source English for all catalog keys.

## Risks
- No effective localization:
  - `msgfmt --statistics`: `0 translated messages, 526 untranslated messages`.
- Potential ambiguity/overlap with `zh_CN` and `zh_TW` can cause expectations mismatch if locale negotiation prefers `zh`.
- Stale translator metadata indicates low maintenance.

## Study notes
- Operationally this file is close to POT snapshot content.
- If locale selection resolves to `zh` before region-specific variants, users may receive untranslated English despite existing `zh_CN`/`zh_TW` catalogs.
- Keep format-string integrity checks mandatory for future contributions.
