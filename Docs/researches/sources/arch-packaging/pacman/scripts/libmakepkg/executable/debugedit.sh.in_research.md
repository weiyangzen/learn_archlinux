# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/debugedit.sh.in

## Purpose
Checks for `debugedit` when debug package/source path rewriting features are requested.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_DEBUGEDIT_SH`: include guard.
- `executable_functions+=('executable_debugedit')`.
- `executable_debugedit()`: runs only for build-relevant modes (`SOURCEONLY` or `BUILDPKG`).
- Condition: `check_option "debug" "y"` then `type -p debugedit`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `debugedit`.

## Integration role
Protects debug package pipeline by validating required tool availability before packaging work proceeds.

## Risks
- Mode gating (`SOURCEONLY || BUILDPKG`) may skip check in nonstandard invocation paths.
- Verifies existence only, not feature compatibility/version.

## Study notes
Newer module (copyright starts 2022) compared to older executable checks, reflecting later debug pipeline integration.
