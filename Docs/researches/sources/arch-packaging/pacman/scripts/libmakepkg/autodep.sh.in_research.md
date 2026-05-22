# Research: sources/arch-packaging/pacman/scripts/libmakepkg/autodep.sh.in

## Purpose
Top-level loader and dispatcher for automatic dependency/provides detection hooks.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_AUTODEP_SH`
- Library root: `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`
- Registry array: `autodep_functions`
- Entrypoint: `generate_autodeps()` iterates all registered hook functions.

## Dependencies
- Dynamically sources `"$MAKEPKG_LIBRARY/autodep/"*.sh`.
- Assumes submodules append callable names into `autodep_functions`.

## Integration Role
Acts as orchestration layer between makepkg core and feature-specific autodep providers; keeps core logic generic while enabling pluggable scanners.

## Risks
- If glob resolves unexpectedly (missing directory or unmatched pattern behavior), source/load behavior depends on shell settings.
- No per-hook error capture in dispatcher; failures propagate per function semantics and may be non-obvious without logging.

## Study Notes
- Pure plugin architecture: this file contributes control flow, while logic lives in `autodep/` submodules.
