# Research: sources/arch-packaging/pacman/scripts/libmakepkg/integrity/meson.build

## Purpose
Meson build descriptor for installing the libmakepkg `integrity` module scripts.

## Important symbols and config
- `libmakepkg_module = 'integrity'`
- `sources`: list of template shell scripts:
- `generate_checksum.sh.in`
- `generate_signature.sh.in`
- `verify_checksum.sh.in`
- `verify_signature.sh.in`
- `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`
- `custom_target(...)` with `SCRIPT_EDITOR` transforms `.in` templates to installed scripts.

## Dependencies
- Meson variables/tools provided by parent build:
- `SCRIPT_EDITOR`
- `get_option('datadir')`
- Standard Meson functions: `join_paths`, `custom_target`, `underscorify`.

## Integration role
Connects integrity script templates to packaging/install pipeline; ensures runtime scripts are generated and installed under `.../share/makepkg/integrity`.

## Risks and edge cases
- Depends on correct `SCRIPT_EDITOR` behavior to substitute template tokens (e.g., `@libmakepkgdir@`, `@DEBUGSUFFIX@`).
- Install path tied to `datadir`; nonstandard layouts depend on upstream Meson configuration correctness.

## Study notes
- Uses one looped `custom_target` per source template, keeping module expansion concise and uniform.
