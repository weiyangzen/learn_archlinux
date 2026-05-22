# Research: sources/arch-packaging/pacman/scripts/po/bg.po

## Purpose
Bulgarian (`bg`) GNU gettext catalog for pacman scripts domain `pacman-scripts`.

## Important symbols/config
- Header metadata:
  - `Language: bg`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - Transifex team link and named translator history in comments.
- Scope metrics (full-file scan):
  - 377 translatable entries (non-header `msgid`)
  - 359 translated, 18 untranslated (`msgfmt --statistics`)
  - 2 plural blocks; translated
  - 202 `sh-printf-format` entries
- Same core source concentration as other locales: `makepkg.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in` dominate references.

## Dependencies
- GNU gettext runtime and build tooling.
- Upstream source string extraction from `POTFILES.in` content.
- Format-check pipeline (`msgfmt -c --check-format`) currently clean.

## Integration role
Provides near-complete Bulgarian localization for pacman script UX, including build workflow, keyring operations, source retrieval/integrity, and lint/tidy operations.

## Risks
- Remaining 18 untranslated entries are mostly option/help or caution text; this can produce mixed-language output in help diagnostics.
- Placeholder-heavy strings still require strict translator discipline to avoid runtime formatting faults.
- Header revision timestamp appears static and may reduce traceability of true synchronization date.

## Study notes
- This file has the best completion in the sampled group.
- No fuzzy entries were present, suggesting unresolved merge markers are not accumulating.
