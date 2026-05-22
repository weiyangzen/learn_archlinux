# Research: sources/arch-packaging/pacman/lib/libalpm/po/ko.po

## Purpose
Korean GNU gettext translation catalog for `libalpm` messages.

## Important Symbols / Config
- Catalog type: `.po` locale file (`Language: ko`, UTF-8).
- Header metadata highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Plural-Forms: nplurals=1; plural=0;`
- Message format markers:
  - Extensive `c-format` use (234 occurrences).
- Coverage (`msgfmt --statistics`): `213 translated`, `21 untranslated`.

## Dependencies
- GNU gettext compile/runtime catalog stack.
- msgid source of truth from `libalpm.pot`.
- References major message emitters in libalpm C sources (`error.c`, `util.c`, `hook.c`, `signing.c`, `dload.c`, `sync.c`, `be_local.c`).

## Integration Role
Supplies Korean localization for backend package management diagnostics and state messages during sync/install/remove/update flows and verification stages.

## Risks
- Moderate untranslated tail (21) still produces mixed language output.
- Old revision metadata can obscure current maintenance status.
- Any edits require placeholder validation due to pervasive format strings.

## Study Notes
- File size/shape: 37,157 bytes, 1,243 lines.
- Terminology coverage includes package metadata parsing, dependency failures, conflict handling, checksum/signature validation, hook/scriptlet execution, and cache/database handling.
- Compared with other partial locales in this group, Korean coverage is relatively high.
