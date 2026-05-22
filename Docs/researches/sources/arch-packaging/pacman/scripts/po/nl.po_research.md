# Research: sources/arch-packaging/pacman/scripts/po/nl.po

## Purpose
Dutch (`nl`) GNU gettext catalog for pacman scripts and libmakepkg messages. Provides end-user CLI output localization for makepkg/pacman helper scripts.

## Important symbols/config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Language: nl`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language-Team` points to Transifex Dutch team.
  - Plural rule: `nplurals=2; plural=(n != 1);`
- Full-file metrics:
  - `352 translated`, `25 untranslated` messages (`msgfmt --statistics`)
  - `378` `msgid` entries, `202` `sh-printf-format` entries, `2` pluralized entries
  - `69` referenced source files mirrored from template
- Sample untranslated message domains still present:
  - key management / signature trust messages
  - repo lock retry (`--wait-for-lock`) related strings
  - selected lint/validation errors in libmakepkg

## Dependencies
- Synchronized with `pacman-scripts.pot`; updated via gettext merge workflows.
- Consumed at runtime by shell scripts through gettext lookup (domain: pacman scripts translations).
- Must maintain placeholder compatibility for `sh-printf-format` entries.

## Integration role
Locale overlay for the shared pacman script message set. It does not alter script logic, but directly affects UX, diagnostics clarity, and operator response quality for Dutch-speaking users.

## Risks
- `25` untranslated strings indicate partial fallback to English in current UX.
- Mixed maintenance history (many translators across years) can produce style inconsistency across subcommands.
- Format-string entries are high risk if placeholders are accidentally reordered/omitted in future edits.

## Study notes
- Catalog passes strict format checks (`msgfmt -c` succeeded).
- Coverage is functional but not complete; unresolved gaps cluster around newer or less-common error paths.
