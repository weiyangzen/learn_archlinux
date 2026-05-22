# Research: sources/arch-packaging/aurweb/po/ro.po

## Purpose
Romanian (`ro`) gettext catalog for `aurweb` interface text, including package listings, orphan/adoption requests, votes, comments, notifications, and account management.

## Important Symbols / Config
- Catalog type: `.po` (UTF-8 gettext message catalog).
- Header keys:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: ro`
  - `Plural-Forms: nplurals=3; plural=(n==1?0:(((n%100>19)||((n%100==0)&&(n!=0)))?2:1));`
- Format flags observed:
  - `php-format`: 66 entries
  - `python-brace-format`: 19 entries
- Pluralized entries: 5 blocks; one plural block is untranslated (`~%d day(s) left`).

## Completeness / Quality Signals
- `msgfmt --check --statistics`: **322 translated**, **204 untranslated** messages.
- Structural counts: 527 `msgid` blocks including header.
- Empty `msgstr` lines: 207.
- Syntax/format validation passed.

## Dependencies
- Uses gettext plural/formats conventions with both PHP and Python-brace placeholder styles.
- Extracted source references map to:
  - `template/` (341 refs)
  - `html/` (165 refs)
  - `lib/` (110 refs)
  - `scripts/` (23 refs)
  - `aurweb/` (18 refs)
  - `templates/` (15 refs)

## Integration Role
Romanian localization layer for `aurweb`; partial coverage means fallback-to-English behavior across many UI strings.

## Risks
- 204 untranslated strings create significant mixed-language UX.
- Header revision date remains `2011`, potentially masking actual translation recency.
- High count of format-flagged entries means placeholder mismatch risk during edits.
- Presence of `templaets/` reference typo reflects minor but persistent source reference hygiene issue.

## Study Notes
- Complete high-traffic and status-driven strings first (search results, requests, account actions).
- Validate any updates with `msgfmt --check --statistics` to keep plural/placeholder correctness.
- Compare against fully translated `pt_BR` process discipline for maintenance workflow ideas.
