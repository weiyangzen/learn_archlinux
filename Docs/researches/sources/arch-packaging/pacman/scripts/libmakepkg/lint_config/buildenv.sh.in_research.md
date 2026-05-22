# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/buildenv.sh.in

## Purpose
Validates `makepkg.conf` arrays `BUILDENV` and `OPTIONS` against hardcoded allowed option names and registers the check function with the lint pipeline.

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_BUILDENV_SH`
- Registry hook: `lint_config_functions+=('lint_buildenv')`
- Validator function: `lint_buildenv()`
- Allowed values:
  - `known_buildenv=(ccache check color distcc sccache sign)`
  - `known_option=(autodeps debug docs emptydirs libtool lto purge staticlibs strip zipman)`
- Template substitution var: `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/util/message.sh"` for `error` and i18n message handling (`gettext`).
- Relies on global arrays `BUILDENV` and `OPTIONS` from parsed `makepkg.conf` context.

## Integration Role
Part of `libmakepkg/lint_config` module; its function is invoked by the central config linter to reject unknown option tokens (including handling `!option` negation syntax).

## Risks
- `lint_buildenv()` sets `ret=1` on errors but does not `return $ret`; function exit code can stay success, reducing enforcement reliability if callers depend on return status.
- Allowed option lists are static; newly introduced options require code updates or valid configs will be flagged as unknown.

## Study Notes
- Uses `continue 2` to escape nested loops once a match is found.
- Error format explicitly names the affected array and offending token.
