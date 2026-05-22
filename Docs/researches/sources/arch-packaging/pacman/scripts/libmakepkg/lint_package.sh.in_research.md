# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package.sh.in

## Purpose
Runs packaging-output lint checks against staged package directory content.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_LINT_PACKAGE_SH`
- Imports: `util/message.sh`, `util/util.sh`
- Registry: `lint_package_functions`
- Entrypoint: `lint_package()`
- Context setup: `cd_safe "$pkgdir"` and user-facing message `Checking for packaging issues...`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/lint_package/"*.sh` rule modules.
- Uses `cd_safe`, `msg`, `gettext` helpers.

## Integration Role
Acts late in packaging flow to detect policy/structure issues before artifact finalization.

## Risks
- Correctness assumes `pkgdir` is initialized and accessible.
- Wrapper continues all lints even after failures; good coverage but may compound noise in noisy builds.

## Study Notes
- Return aggregation pattern supports CI-style fail-at-end behavior.
