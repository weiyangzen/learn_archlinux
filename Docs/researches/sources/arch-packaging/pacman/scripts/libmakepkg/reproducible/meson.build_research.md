# Research: sources/arch-packaging/pacman/scripts/libmakepkg/reproducible/meson.build

## Purpose
Defines Meson build/install rules for the `libmakepkg` `reproducible` module scripts. It currently processes and installs `source_date_epoch.sh.in` into the makepkg data directory tree.

## Important Symbols / Config
- `libmakepkg_module = 'reproducible'`: module namespace used in target naming and install path.
- `sources = ['source_date_epoch.sh.in']`: list of input template scripts for this module.
- `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`: final install destination under data dir.
- `custom_target(...)`:
  - target name: `reproducible_<underscored_source_name>`
  - command: `[ SCRIPT_EDITOR, '@INPUT@', '@OUTPUT@' ]` (template editing/substitution stage)
  - output: `@BASENAME@` (drops `.in` suffix behavior depends on editor script conventions)
  - `install: true`, `install_dir: output_dir`

## Dependencies
- Meson functions/macros: `join_paths`, `get_option`, `custom_target`, foreach semantics.
- External build helper variable/tool: `SCRIPT_EDITOR` (defined elsewhere in pacman Meson config).
- Input template file dependency: `source_date_epoch.sh.in`.

## Integration Role
This file is the packaging/build-system bridge that ensures runtime reproducibility helper scripts are generated from templates and installed to makepkg’s library data location. It links source templates to installed shell modules consumed at makepkg runtime.

## Risks
- If `SCRIPT_EDITOR` behavior changes or is missing, template substitution/install output can silently diverge.
- Additional reproducibility scripts must be manually added to `sources`; omissions cause missing runtime features.
- Install path depends on `datadir`; distro overrides may relocate scripts unexpectedly if not aligned with runtime lookup.

## Study Notes
- The file is intentionally minimal and declarative; all logic is in the shell module.
- Foreach structure suggests easy extension for more reproducibility helpers.
- Naming convention (`module + '_' + src.underscorify()`) helps avoid target collisions across modules.
