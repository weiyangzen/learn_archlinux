# Research: sources/arch-packaging/pacman/lib/libalpm/po/hu.po

## Purpose
Hungarian GNU gettext translation catalog for `libalpm` (pacman backend library). It localizes runtime diagnostics and transaction/status strings emitted from libalpm core modules.

## Important Symbols / Config
- Catalog type: `.po` locale file (`Language: hu`, UTF-8).
- Header metadata highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Message format markers:
  - Widespread `#, c-format` usage (234 occurrences), meaning placeholder ordering and type safety matter.
- Coverage (`msgfmt --statistics`): `234 translated messages`.

## Dependencies
- GNU gettext toolchain (`msgfmt`, catalog merge/update workflow).
- Upstream template: `sources/arch-packaging/pacman/lib/libalpm/po/libalpm.pot`.
- String sources referenced by `#:` comments, primarily:
  - `lib/libalpm/error.c`
  - `lib/libalpm/util.c`
  - `lib/libalpm/hook.c`
  - `lib/libalpm/signing.c`
  - `lib/libalpm/add.c`, `dload.c`, `sync.c`, `be_local.c`

## Integration Role
Provides Hungarian user-facing text for package database operations, dependency/conflict checks, signature validation, downloads, hook execution, and transaction failures. It is compiled into binary `.mo` assets and loaded by locale at runtime.

## Risks
- `PO-Revision-Date` remains very old (`2010-11-29`), while translator tag includes 2025 activity; metadata staleness can reduce traceability.
- Heavy `c-format` surface means accidental placeholder mismatch can cause malformed logs or runtime format issues.
- Any new msgids added in the `.pot` may silently fall back to English until catalog updates are propagated.

## Study Notes
- File size/shape: 39,311 bytes, 1,305 lines.
- Domain coverage includes keyring/PGP, checksums, disk-space checks, package cache, and transaction orchestration terminology.
- As with other locale catalogs in this directory, source-reference distribution indicates most localization pressure comes from `error.c` and execution-path utility/hook/signing code.
