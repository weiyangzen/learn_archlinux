# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild.sh.in

## Purpose
Dispatches PKGBUILD lint validations.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_LINT_PKGBUILD_SH`
- Import: `util/message.sh`
- Registry: `lint_pkgbuild_functions`
- Entrypoint: `lint_pkgbuild()`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/lint_pkgbuild/"*.sh` check modules.

## Integration Role
Central execution hub for syntax/semantic PKGBUILD checks before build phases consume metadata.

## Risks
- Depends entirely on external rule modules for depth and quality of validation.
- Wrapper itself provides no pre-check for empty registry, so silently no-op behavior is possible if plugins fail to load.

## Study Notes
- Small and intentionally thin; consistent with libmakepkg plugin-dispatch design.
