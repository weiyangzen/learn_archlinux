# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/ccache.sh.in

## Purpose
Validates that `ccache` is installed when the `ccache` build option is enabled in makepkg.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_CCACHE_SH`: include guard to avoid double sourcing.
- `MAKEPKG_LIBRARY`: library root (templated as `@libmakepkgdir@`).
- `executable_functions+=('executable_ccache')`: registers checker callback.
- `executable_ccache()`: checks `check_buildoption "ccache" "y"`, then `type -p ccache`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `ccache`.

## Integration role
Part of libmakepkg executable preflight checks. It hard-fails early if compiler cache is requested but unavailable.

## Risks
- Depends on correct build option resolution from `check_buildoption`.
- Failure is binary presence only; does not validate `ccache` runtime configuration.

## Study notes
Matches the standard module template used by sibling executable checks: guard, source utils, register function, conditionally test tool.
