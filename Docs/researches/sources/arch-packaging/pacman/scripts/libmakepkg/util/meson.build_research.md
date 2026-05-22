# Research: `meson.build`

## Purpose
Build-system manifest for installing util module shell scripts into makepkg data directory with template processing.

## Important Symbols / Config
- `libmakepkg_module = 'util'`.
- `sources` list enumerates all util `*.sh.in` inputs.
- `custom_target(...)` per source:
  - `command : [ SCRIPT_EDITOR, '@INPUT@', '@OUTPUT@' ]` applies token substitutions / script editing.
  - `install : true` to `join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`.

## Dependencies
- Meson build environment.
- `SCRIPT_EDITOR` tool/variable defined in broader build configuration.

## Integration Role
Single registration point tying util source templates to generated installed runtime scripts.

## Risks
- Omitting a util script from `sources` excludes it from installation.
- Build correctness depends on `SCRIPT_EDITOR` behavior and replacement tokens in `*.in` files.

## Study Notes
- Output filename is `@BASENAME@` (drops `.in`) to produce runtime `.sh` modules.
