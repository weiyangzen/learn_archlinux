# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/meson.build

## Purpose
Build-system manifest for installing `libmakepkg/source` shell modules. Defines source module list and generates install targets from `.sh.in` templates.

## Important symbols and config
- `libmakepkg_module = 'source'`.
- `sources` array includes:
  - `bzr.sh.in`, `file.sh.in`, `fossil.sh.in`, `git.sh.in`, `hg.sh.in`, `local.sh.in`, `svn.sh.in`.
- `foreach src : sources` loop:
  - Computes `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`.
  - Creates `custom_target(...)` per source using `SCRIPT_EDITOR` command with `@INPUT@` and `@OUTPUT@`.
  - Output name uses `@BASENAME@` (drops `.in`).
  - Installs generated scripts into `output_dir`.

## Dependencies
- Meson build system primitives: `custom_target`, `join_paths`, `get_option`.
- External variable/tool expected from parent build: `SCRIPT_EDITOR`.

## Integration role
Wires the source-handler scripts into pacman/makepkg installation layout. Without this, source backends would not be transformed/installed into runtime script directory.

## Risks and edge cases
- Omitting a handler from `sources` silently excludes it from installation.
- `SCRIPT_EDITOR` correctness is critical; malformed template processing could break runtime scripts.

## Study notes
- Central registration point for this module family.
- Tree is intentionally data-driven (single list + loop) to reduce duplication.
