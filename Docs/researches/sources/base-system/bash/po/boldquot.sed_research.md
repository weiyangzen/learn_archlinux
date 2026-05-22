# Research: `sources/base-system/bash/po/boldquot.sed`

## Purpose
Sed transformation script used by gettext PO generation flow for the `en@boldquot` pseudo-locale. It rewrites quote styles and injects ANSI bold start/end escape codes around localized quotation marks.

## Important symbols / config
- Core replacements:
  - ASCII double quotes to Unicode curly quotes.
  - Backtick/apostrophe quote pairs to Unicode single curly quotes.
  - Guard replacement `s/“”/""/g` to avoid empty-quote artifacts.
- ANSI styling injection:
  - Opening quote gets `ESC[1m` (bold on).
  - Closing quote gets `ESC[0m` (reset).
- Script is UTF-8 text with literal escape sequences.

## Dependencies
- Executed by `sed` and consumed through gettext tooling pipeline.
- `sources/base-system/bash/po/Rules-quot` references it indirectly via:
  - `$(MSGFILTER) sed -f <variant>.sed`
  - For `en@boldquot`, `<variant>` resolves to `boldquot`.
- Relies on GNU sed behavior (`po/README` notes GNU sed requirement).

## Integration role in repository
- Included in PO distribution inputs via `Rules-quot` (`DISTFILES.common.extra1` includes `boldquot.sed`).
- Participates only in special English quote-variant catalog generation (`en@boldquot.po`), not general language catalogs like `bg.po`.
- Helps create visually emphasized quotes in generated translation outputs for diagnostics/testing/presentation scenarios.

## Risks / maintenance notes
- ANSI escape injection can leak styling if downstream consumers strip/mishandle reset codes.
- Quote normalization patterns are regex-based and may over/under-match edge-case punctuation.
- Portability risk exists with non-GNU sed implementations.

## Study notes
- This is a build-time text-filter asset, not a runtime program component.
- Any change should be validated by regenerating `en@boldquot.po/.gmo` and checking terminal/UI rendering of quoted messages.
