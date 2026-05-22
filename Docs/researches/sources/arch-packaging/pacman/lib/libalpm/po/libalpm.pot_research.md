# Research: sources/arch-packaging/pacman/lib/libalpm/po/libalpm.pot

## Purpose
gettext POT template for `libalpm`; canonical source of extractable translatable msgids for all locale `.po` files in this directory.

## Important Symbols / Config
- File type: GNU gettext template (`.pot`, ASCII text).
- Header metadata:
  - `Project-Id-Version: libalpm`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - Placeholder translator fields (`PO-Revision-Date: YEAR-MO-DA...`, `charset=CHARSET`), expected for templates.
- Entry/format shape:
  - `msgfmt --statistics`: `0 translated`, `234 untranslated` (template baseline).
  - Contains one fuzzy marker in header block.
  - `c-format` flags are pervasive (234 occurrences), indicating most messages use printf-style placeholders.

## Dependencies
- Generated from libalpm source set referenced via `#:` comments (notably `error.c`, `util.c`, `hook.c`, `signing.c`, `add.c`, `dload.c`, `sync.c`, `be_local.c`).
- Acts as upstream input to locale catalogs through `msgmerge`.
- Requires gettext tooling for regeneration, validation, and downstream merge.

## Integration Role
Defines localization contract for pacman/libalpm messages. Any msgid additions/changes here propagate to all language files and drive translation backlog/fuzzy churn.

## Risks
- Template churn can create widespread untranslated/fuzzy states across locales if merges are not coordinated.
- Placeholder changes in `c-format` strings are high-risk and must be synchronized carefully with translations.
- Header placeholders are intentionally non-runtime but can confuse audits if interpreted as locale metadata.

## Study Notes
- File size/shape: 25,288 bytes, 1,222 lines.
- Message domains cover full backend lifecycle: package DB operations, transactions, dependency/conflict checks, download and integrity verification, and signature/keyring logic.
- Top reference density in `error.c` confirms error text is the dominant localization surface.
