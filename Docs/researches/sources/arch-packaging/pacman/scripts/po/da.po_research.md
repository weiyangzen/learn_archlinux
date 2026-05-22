# Research: sources/arch-packaging/pacman/scripts/po/da.po

## Purpose
Danish (`da`) GNU gettext catalog for `pacman-scripts`. Provides localized output for makepkg, pacman-key, repo-add, integrity/lint helpers, and utility modules.

## Important symbols and config
- Catalog type: PO file (`UTF-8`), 1936 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `POT-Creation-Date: 2025-11-01 20:25+1000`
- `Language: da`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry volume:
- 378 PO entries total including header (377 translatable messages).
- `msgfmt --statistics`: 346 translated, 31 untranslated, 0 fuzzy.
- Formatting contracts:
- 202 entries marked `#, sh-printf-format`.
- 2 pluralized message groups are currently untranslated in this locale.
- Highest reference concentration:
- `scripts/makepkg.sh.in` (119)
- `scripts/pacman-key.sh.in` (77)
- `scripts/repo-add.sh.in` (63)

## Dependencies
- gettext toolchain and runtime locale loading.
- Source-string parity with pacman script templates and libmakepkg module diagnostics.

## Integration role
This file is the Danish locale artifact for pacman shell tooling. It determines how help, warnings, and error messages render for Danish-speaking users across build, keyring, and repository workflows.

## Risks
- Translation coverage gap is significant (31 untranslated), concentrated in:
- help/option text (`--dir`, `--verbose`, `--wait-for-lock`)
- key management messages (`Disabled %s key.`, `Locally signed %s key.`, trust/verification errors)
- lint/integrity diagnostics and debug symbol copy message
- Old header metadata (`PO-Revision-Date: 2011-08-08`, older translator stamp) suggests maintenance drift.
- Untranslated CLI/help strings can produce mixed-language UX and inconsistent operator guidance.

## Study notes
- Structural quality is still good: no fuzzy entries, no obsolete entries, and placeholder-bearing strings remain parse-valid under gettext checks.
- The untranslated set includes both user-help and failure-path text, so prioritizing completion would materially improve troubleshooting clarity.
