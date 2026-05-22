# Research: sources/arch-packaging/pacman/scripts/libmakepkg/util.sh.in

## Purpose
Top-level utility aggregator for makepkg shell helper modules.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_UTIL_SH`
- Library root default: `@libmakepkgdir@`
- Behavior: source all scripts in `"$MAKEPKG_LIBRARY/util/"*.sh`.

## Dependencies
- Depends entirely on util submodule files for exposed API surface.

## Integration Role
Provides a single inclusion point so callers can load common utility functions without enumerating each util script manually.

## Risks
- Broad wildcard sourcing can introduce symbol collisions or load-order coupling across util scripts.
- No explicit exported symbol contract in this wrapper.

## Study Notes
- Minimal by design; follows idempotent include-guard pattern used throughout libmakepkg.
