# Research: sources/arch-packaging/pacman/scripts/po/pt.po

## Purpose
Portuguese (`pt`) GNU gettext catalog for pacman scripts/libmakepkg, localizing command help text, build progress, error handling, and key/repo maintenance messages.

## Important symbols/config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Language: pt`
  - `Last-Translator: André Moreira <afrmscb@gmail.com>, 2025`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - Plural rule: `nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Full-file metrics:
  - `376 translated`, `1 untranslated` message (`msgfmt --statistics`)
  - `378` `msgid` entries, `202` `sh-printf-format` entries, `2` pluralized entries
  - `69` referenced source files
- Translation coverage is effectively complete relative to peers in this group.

## Dependencies
- Kept in sync from `pacman-scripts.pot` via gettext tooling.
- Loaded at runtime by pacman shell scripts for Portuguese localization.
- Requires strict format placeholder consistency for `sh-printf-format` entries.

## Integration role
Near-complete locale implementation for Portuguese users, covering most operational paths across package building, dependency handling, key management, and repository updates.

## Risks
- Single remaining untranslated message can still produce isolated English fallback.
- Some phrasing appears potentially ambiguous in context (for example, negation-sensitive diagnostics), so semantic QA in real command flows remains important even when format checks pass.
- Future template updates may quickly regress coverage if not continuously merged.

## Study notes
- `msgfmt -c` validation passes.
- Among analyzed locales, this file is the most current/complete and is a good reference baseline for translation parity checks.
