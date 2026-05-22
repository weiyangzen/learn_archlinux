# Research: sources/arch-packaging/pacman/lib/libalpm/po/br.po

## Purpose
Breton gettext catalog for libalpm.

## Important symbols/config
- Header: `Language: br`.
- Complex plural rule with `nplurals=5` and multi-branch expression.
- `POT-Creation-Date: 2025-11-01 17:34+1000`.
- `PO-Revision-Date: 2010-11-29 23:17+0000` (stale header metadata).
- Metrics: 234 msgids, 243 reference blocks, 0 fuzzy entries, ~53 untranslated entries.

## Dependencies
- gettext toolchain/domain alignment with other locales.
- Uses shared extracted msgids from libalpm source map.

## Integration role
- Delivers Breton-language output for package management events and errors.

## Risks
- High untranslated count means partial localization in real workflows.
- Complex plural handling increases potential QA burden despite zero fuzzy flags.

## Study notes
- Core operational strings are translated; many advanced hook/signing/sandbox messages remain untranslated.
