# Research: `sources/arch-packaging/aurweb/po/hi_IN.po`

## Purpose
Hindi (India) (`hi_IN`) gettext catalog for `aurweb`, translating user/account/package-management flows and system notices used by web pages, templates, and backend-generated text.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: hi_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Panwar108 ... 2018,2020-2022`
- Translation units:
  - `msgid` entries: 469
  - `msgid_plural` entries: 5
  - `#, php-format` flagged entries: 66
- Completeness signal:
  - `msgstr ""` lines: 28
  - Heuristic untranslated entries: 18
  - Untranslated examples include role-critical labels such as `Package Maintainer` and maintainer-only permission strings.

## Dependencies
- aurweb gettext domain resolution and locale selection.
- Shared string sources identical to other locale files (`html/*`, `template/*`, `lib/*`, `aurweb/routers/*`, `scripts/notify.py`).
- Formatting safety depends on exact placeholder retention in `php-format` entries.

## Integration Role
Provides Hindi localization for core AUR workflows and account management. Since this locale has partial gaps, aurweb will typically fall back to source English per missing message while still rendering translated neighbors.

## Risks
- Mixed-language UX from untranslated entries in authorization and governance flows may confuse users during sensitive actions.
- Any future edits to untranslated `php-format` strings need strict placeholder validation.
- Incomplete translation in role-related labels can introduce ambiguity in moderation/admin contexts.

## Study Notes
- Uses 2-form plural logic, simpler than Hebrew/Croatian but still must align with pluralized `msgid_plural` units.
- Source-reference footprint matches other locale files (73 unique files), indicating parity of message universe rather than extraction drift.
- Recommended audit focus: remaining untranslated maintainer/admin strings first.
