# Research: sources/arch-packaging/pacman/src/pacman/deptest.c

## Purpose
Implements dependency satisfiability test mode (`-T`), used heavily by tooling such as `makepkg`.

## Important Symbols
- Entry point: `pacman_deptest(alpm_list_t *targets)`.
- Core logic: checks each dependency string against local DB exact package names and satisfiers.
- Exit behavior: returns `0` when all satisfied, `127` when missing deps exist.

## Dependencies
- libalpm local DB and satisfier lookup APIs (`alpm_db_get_pkg`, `alpm_find_satisfier`).
- Global config handle.

## Integration Role
- Called via `PM_OP_DEPTEST` from `pacman.c`.
- Provides machine-friendly stdout list of unsatisfied dependency expressions.

## Risks
- Simple lookup model depends on current local package cache state only.

## Study Notes
- Output is one missing dep per line; no extra decoration for script consumption.
