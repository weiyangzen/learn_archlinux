# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/meson.build

## Purpose
Build-system manifest that installs libmakepkg `executable` module scripts from `.sh.in` templates.

## Important symbols/config
- `libmakepkg_module = 'executable'`.
- `sources` list enumerates 12 shell template files in this module.
- `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`.
- `custom_target(...)` with `SCRIPT_EDITOR` transforms each input template into installed script output (`@BASENAME@`).

## Dependencies
- Meson build environment.
- `SCRIPT_EDITOR` helper command defined in broader build configuration.

## Integration role
Controls packaging/installation of runtime checker modules into makepkg data path; links source templates to distributable artifacts.

## Risks
- Missing source entries cause scripts not to be installed.
- Relies on external `SCRIPT_EDITOR` behavior for placeholder processing.

## Study notes
This file is the module-level index tying together all executable checker scripts included in this research group.
