# Research: sources/arch-packaging/pacman/scripts/po/uk.po

## Purpose
Ukrainian (`uk`) gettext message catalog for pacman script stack. It localizes operational output for makepkg, pacman-key, repo-add, database upgrade, VCS sources, and integrity verification tooling.

## Important Symbols and Config
- Catalog format: GNU gettext `.po` (UTF-8 text).
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: uk`
  - `Plural-Forms: nplurals=4; ...` (4-form Ukrainian plural logic expression)
- Uses shell format markers (`#, sh-printf-format`) for variable interpolation safety.
- Coverage metrics: `351 translated`, `26 untranslated`.
- File facts: 1,969 lines, 77,227 bytes, SHA-256 `a0ca6f0ec500f68855f6b075206f775e01699921bbda02e94628bf9a5154f034`.

## Dependencies
- Consumed via gettext lookup at script runtime.
- Depends on upstream POT churn from pacman shell script templates.
- Correct behavior depends on plural-index consistency (`msgstr[0..3]`) and placeholder fidelity.

## Integration Role
- Localizes script messages across 491 unique source-reference points.
- Highest density source files:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22 refs)
- Serves as user-facing diagnostics layer; untranslated strings fallback to English.

## Risks
- Largest untranslated set among this group (26 messages), with multiple CLI options/help lines still English.
- Complex 4-form plural rule increases maintenance risk for pluralized entries if translators edit without validation tooling.
- Incomplete localization in operational error paths can reduce clarity during failure triage.

## Study Notes
- No fuzzy/obsolete entries in current snapshot.
- Untranslated samples include several makepkg option descriptions (`--noextract`, `--skipchecksums`, `--packagelist`, etc.).
- This file is materially larger than `sv`/`tr`, consistent with longer translated strings and 4-form plural entries.
