# Research: sources/arch-packaging/pacman/src/pacman/po/pt.po

## Purpose
European Portuguese (`pt`) gettext translation catalog for Pacman CLI surfaces.

## Important symbols/config
- Catalog metadata header:
  - `Language: pt`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Entry structure:
  - `msgid` count: 360
  - `msgid_plural` count: 8
  - `msgstr`/plural lines: 376
- Formatting markers:
  - 359 `c-format` entries.
- Untranslated coverage snapshot:
  - 30 entries empty.

## Dependencies
- Standard gettext lifecycle (template merge + compiled message catalogs).
- Directly tied to Pacman C source string emitters via references in comments.

## Integration role
- Selected for Portuguese locale users; provides localized output for operations, prompts, errors, and config feedback.
- Participates in same i18n contract as `pacman.pot` and sibling locale files (`pt_BR`, `nl`, `pl`, etc.).

## Risks
- 30 missing translations create user-visible fallback to English in active flows.
- Missing strings are concentrated in parser/config/network diagnostics and command-path messaging (`pacman.c`, `conf.c`), reducing localization consistency where troubleshooting matters most.
- Placeholder integrity risk across nearly all entries (`c-format`) requires strict validation before release.

## Study notes
- File appears actively updated (translator list includes 2025), but not fully synchronized with latest template additions.
- Compared with `pt_BR.po`, this locale has slightly fewer translated entries and similar missing-message categories.
- Recommended review order: config parse errors, mirror/server diagnostics, recursion-depth/path messages.
