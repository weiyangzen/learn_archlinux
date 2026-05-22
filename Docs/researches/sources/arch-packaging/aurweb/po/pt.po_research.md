# Research: sources/arch-packaging/aurweb/po/pt.po

## Purpose
Portuguese (`pt`) GNU gettext catalog for `aurweb` user-facing strings across web pages, templates, account workflows, package request flows, voting, comments, and notifications.

## Important Symbols / Config
- Catalog type: `.po` (UTF-8 gettext message catalog).
- Header keys:
  - `Project-Id-Version: aurweb`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/archlinux/aurweb/-/issues`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: pt`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Format flags observed:
  - `php-format`: 66 entries
  - `python-brace-format`: 19 entries
- Pluralized entries: 5 blocks (`msgid_plural` + `msgstr[0..2]`).

## Completeness / Quality Signals
- `msgfmt --check --statistics`: **119 translated**, **407 untranslated** messages.
- Structural counts: 527 `msgid` blocks (includes header), 537 `msgstr` lines (plural entries add slots).
- Empty `msgstr` lines: 418 (high incompleteness).
- Syntax validation passed (`msgfmt --check` produced no format/syntax errors).

## Dependencies
- Depends on gettext tooling/runtime conventions (`msgid`, `msgstr`, plural slots, format flags).
- Consumed by `aurweb` i18n path for PHP/template rendering.
- Source references point into:
  - `template/` (341 refs)
  - `html/` (165 refs)
  - `lib/` (110 refs)
  - `scripts/` (23 refs)
  - `aurweb/` (18 refs)
  - `templates/` (15 refs)

## Integration Role
Acts as locale payload for Portuguese users. Runtime string resolution in `aurweb` will fall back to source English for untranslated keys, so this file directly affects UX consistency in account, package, and moderation operations.

## Risks
- Major coverage gap (407 untranslated) causes mixed-language UI and weaker usability.
- Stale metadata (`PO-Revision-Date: 2011`) despite newer codebase references can hide maintenance reality.
- Placeholder-sensitive entries (`php-format`, `python-brace-format`) require strict placeholder preservation during updates.
- One extracted source reference prefix appears as `templaets/` (likely typo in source reference path), which can reduce traceability during translator auditing.

## Study Notes
- Priority remediation should target high-frequency flows first: login/account, package request lifecycle, votes, notifications.
- Run `msgmerge` against current POT before translation updates to avoid drift.
- Add CI gate using `msgfmt --check` and a minimum translation coverage metric for this locale.
