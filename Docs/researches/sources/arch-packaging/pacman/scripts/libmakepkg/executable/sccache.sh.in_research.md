# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/sccache.sh.in

## Purpose
Requires `sccache` when compiler cache support via `sccache` build option is enabled.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_SCCACHE_SH`: include guard.
- `executable_functions+=('executable_sccache')`.
- `executable_sccache()`: `check_buildoption "sccache" "y"` then `type -p sccache`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `sccache`.

## Integration role
Provides preflight validation for an alternate compiler cache backend parallel to `ccache` support.

## Risks
- Presence check does not validate cache server/backing storage configuration.

## Study notes
Same logic pattern as `ccache.sh.in`; useful for comparing how makepkg supports multiple cache backends through small pluggable checks.
