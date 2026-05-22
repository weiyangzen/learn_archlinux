# Research: sources/arch-packaging/pacman/scripts/libmakepkg/meson.build

## Purpose
Defines Meson build/install rules for `libmakepkg` top-level modules and their subdirectories.

## Important Symbols / Config
- `libmakepkg_modules`: array of module descriptors (`name`, optional `has_subdir`).
- `custom_target('libmakepkg_<name>')`: transforms `<name>.sh.in` into `<name>.sh` via `SCRIPT_EDITOR`.
- Install destination: `join_paths(get_option('datadir'), 'makepkg')`.
- Conditional `subdir(module['name'])` for modules with nested plugin directories.

## Dependencies
- Meson environment variables/tools: `SCRIPT_EDITOR`, `get_option`, `custom_target`, `join_paths`.
- Requires corresponding `.sh.in` inputs and optional subdir `meson.build` files.

## Integration Role
Build-system backbone that materializes runtime shell modules from templates and recurses into plugin collections.

## Risks
- Module list is authoritative; omissions here exclude modules from installation even if sources exist.
- `SCRIPT_EDITOR` transformation step is a single point for template substitution correctness.

## Study Notes
- `srcinfo` is declared without `has_subdir`, matching its standalone implementation style.
