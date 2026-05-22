# package.h Research

## Purpose
Defines package core data model (`_alpm_pkg_t`), operations vtable, and internal package helper declarations.

## Important Symbols And Config
- `struct pkg_operations`: backend-overridable metadata/list/changelog/mtree accessors.
- `default_pkg_ops` extern declaration.
- `struct _alpm_pkg_t`: metadata fields, dep/provide/conflict lists, filelist, origin union, validation/info levels.
- Internal APIs for load/validate/dup/free/compare/xdata parsing.

## Dependencies
- Includes archive headers and internal `backup.h`, `db.h`, `signing.h`, `alpm.h`.

## Integration Role
- Fundamental package object contract for all local/sync/file-backed package handling.

## Risks
- Struct and vtable are highly coupled; changes require broad coordinated updates.
- Origin union interpretation must match `origin` enum exactly.

## Study Notes
- Header comments explain lazy backend access strategy via function pointers.
