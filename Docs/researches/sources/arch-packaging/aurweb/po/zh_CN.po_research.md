# Research: sources/arch-packaging/aurweb/po/zh_CN.po

## Purpose
Simplified Chinese (`zh_CN`) GNU gettext catalog for `aurweb`. This is an actively populated localization file covering most user-visible workflows.

## Important symbols/config
- Header:
  - `Language: zh_CN`
  - `Language-Team: Chinese (China)`
  - `Last-Translator: lakejason0 <sunliyuan200402@outlook.com>, 2022`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
- Catalog structure:
  - ~526 entries (plus header)
  - `#, php-format`: 66
  - `msgid_plural`: 5
  - `msgctxt`: none
  - Obsolete `#~`: none
- Coverage:
  - `msgfmt --statistics`: `499 translated messages, 27 untranslated messages`.

## Dependencies
- Runtime dependency: gettext locale loading in `aurweb`.
- Build-time validation via gettext tools (`msgfmt`, `msgmerge`).
- Source-key dependency across 73 referenced implementation files.

## Integration role
Primary Simplified Chinese UI translation for account flows, package search/details/actions, moderation/admin functions, and email/notification strings.

## Risks
- Residual untranslated keys exist (not exhaustive):
  - Role/admin terms: `Package Maintainer`, `Package Maintainer & Developer`, `Package Maintainers`
  - Action/permission strings for delete/disown/merge and voting constraints
  - Some UI controls and labels (`Cancel`, `Package name`, `dependencies`, `Show %d more`)
- Inconsistent mixed-language UX where untranslated terms appear among translated content.
- Placeholder-heavy entries (`php-format`) require strict format compatibility testing when completing remaining strings.

## Study notes
- Translation quality appears broadly usable with small but visible gaps concentrated in maintainer-role and action-policy vocabulary.
- Prioritize completion of the remaining untranslated governance/action strings to reduce confusion in privileged workflows.
- Keep CI/local check: `msgfmt --check-format --statistics sources/arch-packaging/aurweb/po/zh_CN.po`.
