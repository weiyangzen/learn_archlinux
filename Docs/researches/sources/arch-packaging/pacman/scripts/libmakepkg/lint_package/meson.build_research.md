# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/meson.build

## Purpose
Meson build definition for installing `libmakepkg` lint-package shell modules after template substitution/editing.

## Important symbols and config
- `libmakepkg_module = 'lint_package'`: module namespace used in output target naming and install path.
- `sources = [...]`: lists module templates built/installed:
  - `build_references.sh.in`
  - `dotfiles.sh.in`
  - `file_names.sh.in`
  - `missing_backup.sh.in`
- `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`: installation destination under shared data dir.
- `custom_target(...)` per source:
  - `command : [ SCRIPT_EDITOR, '@INPUT@', '@OUTPUT@' ]` applies script preprocessing.
  - `output : '@BASENAME@'` strips `.in` and installs final script filename.
  - `install : true`, `install_dir : output_dir` ensures runtime availability.

## Dependencies
- Meson build system.
- `SCRIPT_EDITOR` build helper executable/script supplied by parent build configuration.
- Standard Meson options such as `datadir`.

## Integration role
This file is the packaging/build-time glue that converts lint module templates into installed runtime scripts consumed by makepkg’s lint framework.

## Risks and edge cases
- Omitting a new lint module from `sources` silently prevents installation.
- Behavior depends on `SCRIPT_EDITOR`; misconfiguration can break placeholder replacement (e.g., `@libmakepkgdir@`).
- Install path bound to `datadir`; distro overrides can relocate scripts and must remain consistent with runtime lookup.

## Study notes
- The looped `custom_target` pattern keeps module onboarding simple: add filename to `sources` and the build handles install wiring.
