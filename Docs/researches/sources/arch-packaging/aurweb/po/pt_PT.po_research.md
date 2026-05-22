# Research: sources/arch-packaging/aurweb/po/pt_PT.po

## Purpose
European Portuguese (`pt_PT`) gettext catalog for `aurweb`, translating package interface, account flows, moderation/admin features, and request lifecycle messaging.

## Important Symbols / Config
- Catalog type: `.po` (UTF-8 gettext message catalog).
- Header keys:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: pt_PT`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Format flags observed:
  - `php-format`: 66 entries
  - `python-brace-format`: 19 entries
- Pluralized entries: 5 blocks; some plural blocks remain untranslated (notably `~%d day(s) left`, `~%d hour(s) left`).

## Completeness / Quality Signals
- `msgfmt --check --statistics`: **368 translated**, **158 untranslated** messages.
- Structural counts: 527 `msgid` blocks including header.
- Empty `msgstr` lines: 163.
- Syntax/format validation passed.

## Dependencies
- Depends on gettext runtime and strict formatting placeholder semantics.
- References integrated across:
  - `template/` (341 refs)
  - `html/` (165 refs)
  - `lib/` (110 refs)
  - `scripts/` (23 refs)
  - `aurweb/` (18 refs)
  - `templates/` (15 refs)

## Integration Role
Provides region-specific Portuguese localization where available; untranslated keys fall back to English, producing mixed-language screens in active workflows.

## Risks
- 158 untranslated strings leave user-facing gaps, including time-remaining plural messages in request queues.
- Stale header revision date (`2011`) reduces trust in metadata freshness.
- Placeholder-bearing entries require high care to prevent runtime interpolation issues.
- Shared `templaets/` reference typo indicates upstream extraction/reference quality issue.

## Study Notes
- Prioritize translation completion for workflow-critical and time/status messaging.
- Use `pt_BR` coverage as comparison source, then adapt terminology for Portugal Portuguese.
- Maintain `msgfmt --check` plus optional automated coverage thresholds.
