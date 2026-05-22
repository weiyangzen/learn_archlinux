# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/meson.build

## Purpose
Defines Meson build/install rules for the `lint_config` shell modules in libmakepkg.

## Important Symbols / Config
- Module id: `libmakepkg_module = 'lint_config'`
- Source list includes:
  - `buildenv.sh.in`, `ext.sh.in`, `nproc.sh.in`, `packager.sh.in`, `paths.sh.in`, `source_date_epoch.sh.in`, `variable.sh.in`
- Install location: `join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`
- Generation tool: `SCRIPT_EDITOR` via `custom_target(...)` producing `@BASENAME@` output.

## Dependencies
- Requires Meson variables/options from parent build (`SCRIPT_EDITOR`, `datadir`).
- Depends on template input files in same directory.

## Integration Role
Transforms `.sh.in` templates into installed runtime scripts under `.../share/makepkg/lint_config`, wiring this lint module into package build installation artifacts.

## Risks
- If `sources` list and actual checks drift, checks may exist but not be installed (or vice versa).
- Build correctness depends on external `SCRIPT_EDITOR` behavior for token substitution/editing.

## Study Notes
- `src.underscorify()` is used only for unique target naming, not output file naming.
- All targets set `install: true`, so installation is not optional per file.
