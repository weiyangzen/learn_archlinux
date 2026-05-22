# Research: sources/arch-packaging/pacman/src/pacman/check.h

## Purpose
Declares local package check APIs used by query mode.

## Important Symbols
- `int check_pkg_fast(alpm_pkg_t *pkg);`
- `int check_pkg_full(alpm_pkg_t *pkg);`

## Dependencies
- Requires `alpm_pkg_t` definition from libalpm.

## Integration Role
- Consumed by `query.c` to implement `-Qk` and `-Qkk` behavior.

## Risks
- None at header level; semantic changes in check return codes affect query exit behavior.

## Study Notes
- Minimal interface hides substantial complexity in `check.c`.
