# Research: sources/arch-packaging/pacman/scripts/libmakepkg/integrity.sh.in

## Purpose
Coordinates source integrity verification (checksums, PGP signatures, optional custom verify function).

## Important Symbols / Config
- Guard: `LIBMAKEPKG_INTEGRITY_SH`
- Imports messaging: `util/message.sh`
- Entrypoint: `check_source_integrity()`
- Control flags: `SKIPCHECKSUMS`, `SKIPPGPCHECK`, `VERIFYFUNC`
- Called validators: `check_checksums`, `check_pgpsigs`, `run_verify`

## Dependencies
- Sources all `"$MAKEPKG_LIBRARY/integrity/"*.sh` providers.
- Uses `warning`, `gettext` from message/util layer.

## Integration Role
Implements policy routing for integrity paths based on user/config toggles while keeping underlying algorithms in submodules.

## Risks
- Dual skip mode (`SKIPCHECKSUMS && SKIPPGPCHECK`) disables core authenticity/integrity checks; security relies on user awareness.
- `VERIFYFUNC` depends on external function correctness and trust model.

## Study Notes
- Control-flow is explicit and readable; warning messages are key audit clues for relaxed verification modes.
