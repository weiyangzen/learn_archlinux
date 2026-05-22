# Research: sources/arch-packaging/pacman/scripts/libmakepkg/buildenv/meson.build

## Purpose
Meson build definition that installs processed buildenv shell modules into makepkg’s data directory.

## Important Symbols And Config
- `libmakepkg_module = 'buildenv'`: namespace label used in target naming and install path.
- `sources = [...]`: authoritative list of module templates (`*.sh.in`) in this directory.
- `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`: install destination root.
- `custom_target(...)` loop:
- `command : [ SCRIPT_EDITOR, '@INPUT@', '@OUTPUT@' ]` processes templates before install.
- `output : '@BASENAME@'` drops `.in` suffix in installed artifact name.
- `install : true` with `install_dir : output_dir` enables deploy.

## Dependencies
- Meson variables/macros from parent project (`SCRIPT_EDITOR`, `get_option('datadir')`).
- Source templates in the `sources` list.

## Integration Role
Defines packaging-time transformation/install of buildenv modules consumed at runtime by `makepkg`/`libmakepkg`.

## Risks
- Missing an entry in `sources` silently excludes a module from installation.
- Behavior depends on `SCRIPT_EDITOR`; incorrect preprocessing can produce broken runtime scripts.

## Study Notes
- `src.underscorify()` in target name avoids Meson target-name issues with dots/slashes while keeping deterministic per-file targets.
