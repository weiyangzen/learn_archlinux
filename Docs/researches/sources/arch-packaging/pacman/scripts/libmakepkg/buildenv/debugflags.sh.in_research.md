# Research: sources/arch-packaging/pacman/scripts/libmakepkg/buildenv/debugflags.sh.in

## Purpose
Adds debug-oriented path remapping flags to C/C++ compilation when debug builds are enabled.

## Important Symbols And Config
- `buildenv_functions+=('buildenv_debugflags')`: registers callback into buildenv pipeline.
- Guard condition: `check_option "debug" "y" && ! check_option "buildflags" "n"`.
- `append_once DEBUG_CFLAGS ...` and `append_once DEBUG_CXXFLAGS ...`: appends `-ffile-prefix-map` mappings from `$srcdir` to `${DBGSRCDIR:-/usr/src/debug}/${pkgbase}`.
- `append_once CFLAGS "$DEBUG_CFLAGS"` and `append_once CXXFLAGS "$DEBUG_CXXFLAGS"`: propagates debug flags into active compiler flags.

## Dependencies
- Sources `util/option.sh` (`check_option`) and `util/util.sh` (`append_once`).
- Uses global vars: `srcdir`, `pkgbase`, `DBGSRCDIR`, `DEBUG_CFLAGS`, `DEBUG_CXXFLAGS`, `CFLAGS`, `CXXFLAGS`.

## Integration Role
Provides reproducible-source-path support for debug symbol generation, aligning produced debug info with a deterministic source root expected by downstream tooling/debug packages.

## Risks
- Requires proper `srcdir`/`pkgbase` population; bad values produce malformed remap flags.
- If external configs pre-fill conflicting remap options, `append_once` only prevents exact duplicates, not semantic conflicts.

## Study Notes
- Remapping is gated by both `debug` and `buildflags`; disabling buildflags suppresses this module’s effect even if debug is enabled.
