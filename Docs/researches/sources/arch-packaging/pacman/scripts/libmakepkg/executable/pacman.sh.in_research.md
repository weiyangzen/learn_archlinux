# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/pacman.sh.in

## Purpose
Validates that pacman dependency operations are possible by checking resolved pacman binary path state.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_PACMAN_SH`: include guard.
- `executable_functions+=('executable_pacman')`.
- `executable_pacman()`: activates when dependency/package install flows are enabled (`! NODEPS || DEP_BIN || RMDEPS || INSTALL`).
- Checks `PACMAN_PATH` rather than calling `type -p` directly; error message references `$PACMAN`.

## Dependencies
- Source: `util/message.sh`.
- Upstream initialization expected to populate `PACMAN`/`PACMAN_PATH`.

## Integration role
Early guard for dependency resolution/install pathways before makepkg invokes pacman-related operations.

## Risks
- Correctness depends on upstream pacman path discovery; this module trusts `PACMAN_PATH` state.
- If variables are misconfigured, error messaging may point to expected binary name while root cause is path resolution logic elsewhere.

## Study notes
Distinct from sibling modules by validating an already-resolved variable, not directly probing executable lookup.
