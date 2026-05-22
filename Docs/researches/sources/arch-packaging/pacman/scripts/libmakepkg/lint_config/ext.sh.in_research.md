# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/ext.sh.in

## Purpose
Checks that archive extension config variables start with required prefixes (`SRCEXT` with `.src.tar`, `PKGEXT` with `.pkg.tar`).

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_EXT_SH`
- Registry hook: `lint_config_functions+=('lint_ext')`
- Validator: `lint_ext()`
- Required mapping literals: `'SRCEXT/.src.tar'` and `'PKGEXT/.pkg.tar'`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/util/message.sh"` for `error`/`gettext`.
- Uses indirect expansion `${!var}` to inspect named variables.

## Integration Role
Prevents misconfigured extension values that would break naming conventions for source and binary package artifacts.

## Risks
- Prefix-only validation means malformed suffix components can still pass (for example invalid compression suffix after valid prefix).
- Assumes `SRCEXT`/`PKGEXT` exist in scope; empty values are flagged, but absence handling is delegated to broader config load logic.

## Study Notes
- Splits `VAR/prefix` pairs with `IFS='/' read -r var val`.
- Returns accumulated status (`ret`) correctly.
