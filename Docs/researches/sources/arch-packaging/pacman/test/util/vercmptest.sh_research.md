# Research: sources/arch-packaging/pacman/test/util/vercmptest.sh

## Purpose
Implements a TAP test suite validating `vercmp`/`libalpm` version ordering semantics across numeric, alphanumeric, separator, `pkgrel`, and `epoch` cases.

## Important Symbols / Config
- `source "$(dirname "$0")"/../tap.sh`: Imports TAP helper functions.
- `bin=${1:-${PMTEST_UTIL_DIR}vercmp}`: Selects the target comparator binary from arg1 or environment default.
- `type -p "$bin"`: Preflight binary existence check with bail-out on failure.
- `tap_runtest(ver1, ver2, expected)`: Core helper that checks direct comparison and mirrored reverse comparison by flipping sign.
- `tap_plan 92`: Declares planned TAP assertion count.
- `tap_finish`: Closes and emits final TAP state.

## Dependencies
- Bash runtime.
- TAP helper library: `test/tap.sh` (relative import path via `../tap.sh`).
- Executable under test: `vercmp` (or override path).
- Environment variable: `PMTEST_UTIL_DIR` for default binary resolution.

## Integration Role
Serves as the canonical behavioral regression suite for Arch/Pacman version comparison rules, and is invoked by Meson via `test/util/meson.build`.

## Risks
- If `PMTEST_UTIL_DIR` is unset and `vercmp` is not on `PATH`, test aborts early.
- `tap_plan 92` must stay synchronized with actual assertion count (`tap_runtest` emits 2 assertions per case); drift causes false failures.
- Behavior assumptions (for separators, alpha ordering, epoch normalization) are tightly coupled to current `vercmp` rules; spec changes require broad fixture updates.

## Study Notes
- Test matrix includes mirrored comparisons automatically, reducing duplicated fixtures while verifying antisymmetry.
- Covers manpage-documented prerelease ordering (`a < alpha < b < beta < rc < release`) plus edge cases (`_`, `.`, repeated separators).
- Explicitly verifies that absent/present `pkgrel` compares equal when base version matches.
- Epoch handling is tested for explicit and implicit `0:` compatibility and precedence over version segments.
