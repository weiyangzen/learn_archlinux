# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable.sh.in

## Purpose
Runs executable-presence checks for external tool dependencies.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_EXECUTABLE_SH`
- Registry array: `executable_functions`
- Entrypoint: `check_software()` with aggregate return code.

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/executable/"*.sh` plugins.
- Relies on plugin functions to perform concrete command/tool checks.

## Integration Role
Provides a unified preflight gate to ensure required host tooling exists before packaging actions continue.

## Risks
- Missing or misregistered plugins can silently reduce validation coverage.
- No inline diagnostics here; clarity depends on plugin messaging quality.

## Study Notes
- Pattern mirrors other `libmakepkg` dispatchers: dynamic module discovery + loop execution.
