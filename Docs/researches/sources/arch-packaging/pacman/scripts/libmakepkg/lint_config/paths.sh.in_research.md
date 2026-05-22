# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/paths.sh.in

## Purpose
Validates selected path-like config variables to ensure they do not contain newline characters.

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_PATHS_SH`
- Registry hook: `lint_config_functions+=('lint_paths')`
- Validator: `lint_paths()`
- Checked variables: `BUILDDIR PKGDEST SRCDEST SRCPKGDEST LOGDEST PKGEXT SRCEXT`
- Detection pattern: `[[ ${!i} = *$'\n'* ]]`

## Dependencies
- Sources:
  - `"$MAKEPKG_LIBRARY/util/message.sh"`
  - `"$MAKEPKG_LIBRARY/util/pkgbuild.sh"`
- Uses indirect expansion `${!i}` for dynamic variable lookup.

## Integration Role
Protects shell and file-path handling by catching newline injection/multiline config values in core destination and extension variables.

## Risks
- Only newline is checked; other problematic bytes/whitespace forms are not validated here.
- `util/pkgbuild.sh` is sourced but not directly referenced in this file, creating potential unnecessary coupling/startup overhead.

## Study Notes
- Error output prints only newline characters via substitution `${!i//[^$'\n']}`.
- Uses aggregated `ret` and returns status explicitly.
