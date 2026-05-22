# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/meson.build

## Purpose
Meson build-definition file that installs the tidy module scripts for libmakepkg.

## Important symbols and config
- `libmakepkg_module = 'tidy'`
- `sources` list defines installed templates:
  - `10-docs.sh.in`
  - `10-libtool.sh.in`
  - `10-staticlibs.sh.in`
  - `50-purge.sh.in`
  - `50-strip.sh.in`
  - `50-zipman.sh.in`
  - `90-emptydirs.sh.in`
- `foreach src : sources` builds one `custom_target` per file.
- Install destination: `join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`.
- Transformation command: `[ SCRIPT_EDITOR, '@INPUT@', '@OUTPUT@' ]`.
- Output naming: `@BASENAME@` (drops `.in` extension through Meson template behavior).

## Dependencies
- Meson build system.
- `SCRIPT_EDITOR` helper from surrounding build configuration.
- `datadir` option from Meson project settings.

## Integration role
Build-time glue that turns script templates into installable runtime modules under makepkg’s tidy directory. It controls which tidy components are shipped.

## Risks
- Missing script in `sources` list means module silently not installed.
- Relies on correct behavior of `SCRIPT_EDITOR`; substitution failures can break runtime scripts.

## Study notes
- Naming convention (`NN-name.sh.in`) encodes execution ordering indirectly through module load ordering in consuming framework.
- Single loop keeps module additions low-friction and consistent.
