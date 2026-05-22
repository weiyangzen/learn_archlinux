# Research: sources/arch-packaging/pacman/src/pacman/conf.h

## Purpose
Defines pacman runtime configuration data model and operation/flag enums shared across command modules.

## Important Symbols
- Core structs:
  - `colstr_t`: ANSI color string slots.
  - `config_repo_t`: repo name/servers/usage/siglevel.
  - `config_t`: full CLI/config state, transaction flags, lists, paths, libalpm handle, operation sub-flags.
- Operation enums: `PM_OP_*` plus long-option codes `OP_*` used by getopt parsing.
- Auxiliary enums: clean method flags, locality flags, color mode flags.
- Global config object: `extern config_t *config`.
- API: `enable_colors`, `config_new`, `config_free`, `config_repo_free`, `config_add_architecture`, `parseconfig`, `parseconfigfile`, `setdefaults`.

## Dependencies
- libalpm types, list and siglevel constants.

## Integration Role
- Shared contract for all operational units (`query`, `sync`, `remove`, `upgrade`, callbacks, parser, main).
- Provides central place where CLI parser maps options into state.

## Risks
- Dense bitflag/state model can create invalid combinations if validation in `pacman.c` drifts.

## Study Notes
- Long-option enum values are intentionally offset (`OP_LONG_FLAG_MIN`) to avoid collision with short options.
