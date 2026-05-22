# Research: sources/arch-packaging/aurweb/po/pt_BR.po

## Purpose
Brazilian Portuguese (`pt_BR`) gettext catalog for `aurweb` UI/UX text, covering core package management interactions and account/admin workflows.

## Important Symbols / Config
- Catalog type: `.po` (UTF-8 gettext message catalog).
- Header keys:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Format flags observed:
  - `php-format`: 66 entries
  - `python-brace-format`: 19 entries
- Pluralized entries: 5 blocks with fully populated `msgstr[0..2]`.

## Completeness / Quality Signals
- `msgfmt --check --statistics`: **526 translated** messages (full translation coverage for non-header entries).
- Structural counts: 527 `msgid` blocks including header.
- Empty `msgstr` lines: 1 (header block only).
- Syntax/format validation passed.

## Dependencies
- Uses gettext conventions and format-safe placeholders for PHP/Python-origin strings.
- Integrated against `aurweb` references in:
  - `template/` (341 refs)
  - `html/` (165 refs)
  - `lib/` (110 refs)
  - `scripts/` (23 refs)
  - `aurweb/` (18 refs)
  - `templates/` (15 refs)

## Integration Role
Primary high-quality Lusophone localization for Brazil, likely used as a reference-quality locale in day-to-day `aurweb` operation due to near-complete coverage.

## Risks
- Header `PO-Revision-Date` remains `2011-04-10` while translator history includes updates through 2023; metadata inconsistency can mislead maintenance tracking.
- Any future edits touching `php-format` / `python-brace-format` strings risk runtime formatting failures if placeholders are altered.
- The `templaets/` reference typo appears here as in other locales, indicating extraction/reference hygiene issue upstream.

## Study Notes
- Treat this file as baseline for backfilling `pt` and `pt_PT` gaps.
- Preserve placeholder fidelity exactly during syncs.
- Keep running `msgfmt --check` in CI to catch regressions early.
