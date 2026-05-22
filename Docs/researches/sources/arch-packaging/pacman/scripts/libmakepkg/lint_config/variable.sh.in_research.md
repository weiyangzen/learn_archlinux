# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/variable.sh.in

## Purpose
Enforces expected variable types in `makepkg.conf`: some symbols must be arrays, others must be scalars.

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_VARIABLE_SH`
- Registry hook: `lint_config_functions+=('lint_config_variables')`
- Validator: `lint_config_variables()`
- Array-required set includes: `DLAGENTS`, `VCSCLIENTS`, `BUILDENV`, `OPTIONS`, compression arrays, etc.
- Scalar-required set includes: architecture/toolchain flags, path vars, `PACKAGER`, `GPGKEY`, `PKGEXT`, `SRCEXT`, etc.
- Type checks via helper `is_array` and introspection with `eval "keys=(\"\${!$i[@]}\")"`.

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/util/message.sh"`.
- Requires `is_array` to be available from surrounding runtime environment.
- Relies on known config variable names and bash array introspection semantics.

## Integration Role
Acts as foundational schema validation for config parsing; prevents subtle runtime failures from wrong variable declarations.

## Risks
- Uses `eval` for introspection; low risk here due to fixed internal symbol lists, but still a maintainability/security-sensitive pattern.
- Only validates symbols with at least one key/index; unset variables are not type-enforced by this check.

## Study Notes
- Distinguishes failures with explicit messages: `"should be an array"` vs `"should not be an array"`.
- Returns cumulative status (`ret`) so multiple type issues can be reported in one run.
