# Research: sources/arch-packaging/pacman/lib/libalpm/po/it.po

## Purpose
Italian GNU gettext catalog for `libalpm`, covering localized strings for pacman backend operations.

## Important Symbols / Config
- Catalog type: `.po` locale file (`Language: it`, UTF-8).
- Header metadata highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Message format markers:
  - `c-format` appears broadly (234 occurrences).
- Coverage (`msgfmt --statistics`): `234 translated messages`.

## Dependencies
- GNU gettext compilation and merge process.
- Template dependency on `libalpm.pot` msgids.
- Referenced emitters are primarily libalpm C files (`error.c`, `util.c`, `hook.c`, `signing.c`, `add.c`, `dload.c`, `sync.c`).

## Integration Role
Supplies Italian UI/CLI-level backend messages during package add/remove/sync/upgrade flows, integrity verification, scriptlet/hook execution, and transaction lifecycle reporting.

## Risks
- Although fully translated by statistics, stale or ambiguous translations can persist without string-level review.
- Complex 3-form plural rule increases maintenance risk if pluralized entries are introduced/changed.
- `c-format` heavy catalogs need strict placeholder integrity checks in review.

## Study Notes
- File size/shape: 37,918 bytes, 1,289 lines.
- Translator metadata indicates recent stewardship (2023-2025), suggesting better freshness than older-maintained locales.
- Terminology footprint strongly overlaps all critical libalpm fault paths (dependency errors, signature failures, disk space checks, checksum mismatch, cache operations).
