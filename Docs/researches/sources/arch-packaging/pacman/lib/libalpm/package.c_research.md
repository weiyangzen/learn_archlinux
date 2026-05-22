# package.c Research

## Purpose
Implements package object API accessors, signature retrieval, requiredby/optionalfor computation, package duplication/free lifecycle, and package metadata validation rules.

## Important Symbols And Config
- Accessors: broad `alpm_pkg_get_*` family and changelog/mtree wrappers.
- Query helpers: `alpm_pkg_compute_requiredby`, `alpm_pkg_compute_optionalfor`, `alpm_pkg_find`, `alpm_pkg_should_ignore`.
- Lifecycle internals: `_alpm_pkg_new`, `_alpm_pkg_dup`, `_alpm_pkg_free`, `_alpm_pkg_free_trans`.
- Validation: `_alpm_pkg_check_meta` checks naming/version and local-db path constraints.
- Dispatch model: `default_pkg_ops` vtable with overridable backend operations.

## Dependencies
- Uses db cache iteration, dependency comparisons, backup helpers, signing/filecache helpers, archive types.
- Works with handle error/log infrastructure for diagnostics.

## Integration Role
- Core package abstraction shared by all transaction, db, dependency, and conflict code paths.
- Provides deep-copy semantics needed for conflict records and cache operations.

## Risks
- `_alpm_pkg_dup` mixes fatal and non-fatal return semantics (`-1`, `1`, `0`), requiring careful caller handling.
- Free logic must remain synchronized with struct fields to avoid leaks/double frees.
- Metadata validation rejects malformed packages early; rule changes affect ecosystem compatibility.

## Study Notes
- `alpm_pkg_get_sig` supports embedded base64 signatures and detached `.sig` discovery.
- `_alpm_pkg_free_trans` intentionally preserves shared cache objects while clearing transaction-only links.
