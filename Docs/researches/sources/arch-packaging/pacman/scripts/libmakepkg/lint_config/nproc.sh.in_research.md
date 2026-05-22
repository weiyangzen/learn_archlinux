# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/nproc.sh.in

## Purpose
Validates `NPROC` configuration so it contains only decimal digits, and provides a default when unset.

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_NPROC_SH`
- Registry hook: `lint_config_functions+=('lint_nproc')`
- Validator: `lint_nproc()`
- Defaulting logic: `[[ -z $NPROC ]] && NPROC=1`
- Character check: `[[ $NPROC = *[^[:digit:]]* ]]`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/util/message.sh"` for `error` and `gettext`.
- Depends on global scalar `NPROC` from config context.

## Integration Role
Guards parallelism-related config before build execution so malformed values are detected early.

## Risks
- Mutates global `NPROC` to `1` during lint phase; this is intentional defaulting but is a side effect beyond pure validation.
- Does not enforce numeric range (for example `0` or very large numbers are syntactically valid here).

## Study Notes
- Reports only the invalid character subset via `${NPROC//[[:digit:]]}`.
- Returns non-zero only when invalid characters are present.
