# Research: sources/arch-packaging/pacman/scripts/po/fi.po

## Purpose
Finnish (`fi`) translation catalog for pacman scripts, covering build, keyring, repository, integrity, source-fetch, lint, and utility message surfaces.

## Important symbols/config
- File type: GNU gettext PO (UTF-8 text), size 62,597 bytes, 1,934 lines.
- Header highlights:
  - `Language: fi`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Formatting contract:
  - `202` entries flagged `sh-printf-format`.
  - `msgfmt -c --check-format` passes.
- Coverage snapshot (`msgfmt --statistics`):
  - `295 translated`, `82 untranslated` (377 total).
- Character set behavior:
  - Substantial non-ASCII usage (expected for Finnish orthography), UTF-8 encoded.

## Dependencies
- GNU gettext tooling for validation and binary catalog generation.
- Coupled to messages extracted from pacman script templates and `libmakepkg` modules.

## Integration role
- Delivers Finnish user messaging for most pacman script workflows.
- Same broad scope as peer catalogs (69 referenced script/module files).
- Heaviest linkage remains:
  - `scripts/makepkg.sh.in`
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - `scripts/libmakepkg/*`

## Risks
- Lower completion level among the four inspected catalogs, so Finnish users are more likely to hit untranslated English fallback text.
- Untranslated concentration appears in key management, repo tooling, and some linter/utility strings.
- Older translation metadata relative to template timestamp suggests maintenance lag.

## Study notes
- Plural handling structure is correct for `fi` (`msgstr[0]`, `msgstr[1]` where needed).
- Candidate focus for improvement: pacman-key and repo-add operational messages first, then lint/help lines.
