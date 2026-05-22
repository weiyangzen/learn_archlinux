# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy.sh.in

## Purpose
Runs post-install cleanup and normalization steps on staged package contents.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_TIDY_SH`
- Import: `util/message.sh`
- Arrays: `packaging_options`, `tidy_remove`, `tidy_modify`
- Entrypoint: `tidy_install()`
- Flow: `cd_safe "$pkgdir"` -> announce -> run removal hooks -> run modification hooks.

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/tidy/"*.sh` modules.
- Expects utility function `cd_safe`; likely provided via sourced tidy/util dependencies.

## Integration Role
Applies packaging policy just before archive creation by removing unwanted files and rewriting retained artifacts.

## Risks
- Wrapper does not aggregate/inspect return values from tidy hooks; silent partial failures are possible unless hook scripts self-report clearly.
- Execution order (remove first, modify second) is fixed and may affect custom hook interactions.

## Study Notes
- `readonly` freezes hook arrays after load, reinforcing deterministic pipeline composition.
