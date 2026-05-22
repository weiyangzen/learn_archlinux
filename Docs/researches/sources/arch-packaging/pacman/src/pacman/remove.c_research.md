# Research: sources/arch-packaging/pacman/src/pacman/remove.c

## Purpose
Implements remove mode (`-R`): target resolution (package or local group), transaction prepare/commit, dependency-break reporting, and hold-package confirmation logic.

## Important Symbols
- Entry point: `pacman_remove`.
- Target processing: `remove_target`.
- HoldPkg matching: `fnmatch_cmp` against `config->holdpkg` patterns.

## Dependencies
- libalpm remove transaction APIs and dependency-missing structures.
- Shared transaction helpers (`trans_init`, `trans_release`) and display/prompt helpers.

## Integration Role
- Handles destructive local uninstall operations after option validation from `pacman.c`.

## Risks
- Group fallback may remove many packages; user confirmation is the main safety net.
- Dependency break failures surface at prepare stage; scripts must handle nonzero exits.

## Study Notes
- Tracks explicitly requested removals in `config->explicit_removes` for downstream presentation/logging.
