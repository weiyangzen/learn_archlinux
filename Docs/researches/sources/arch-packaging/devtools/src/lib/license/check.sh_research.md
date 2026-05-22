# Research: `sources/arch-packaging/devtools/src/lib/license/check.sh`

## Purpose
`pkgctl_license_check` validates Arch package repository licensing state. It enforces two layers:
1. Arch-specific local license file conventions (`LICENSE`, `LICENSES/0BSD.txt`, expected 0BSD text).
2. REUSE compliance via `reuse lint` JSON summary.

It returns explicit status codes so callers can distinguish compliant vs failure conditions.

## Important Symbols and Config
- `DEVTOOLS_INCLUDE_LICENSE_CHECK_SH`: include guard to avoid double sourcing.
- `_DEVTOOLS_LIBRARY_DIR`: library root (defaults to `@pkgdatadir@`) used for shared data and helpers.
- `PKGCTL_LICENSE_CHECK_EXIT_COMPLIANT=0` and `PKGCTL_LICENSE_CHECK_EXIT_FAILURE=2`: exported constants for downstream tooling.
- `pkgctl_license_check_usage()`: CLI help text.
- `pkgctl_license_check()`: main routine.
- Uses canonical license text from `${_DEVTOOLS_LIBRARY_DIR}/data/LICENSE`.

## Dependencies
- Internal: `${_DEVTOOLS_LIBRARY_DIR}/lib/common.sh` (notably `die`), environment variable `_DEVTOOLS_COMMAND`.
- System scripts: `/usr/share/makepkg/util/message.sh` (`msg_error`, `msg_success`, style vars).
- External tools: `reuse` (required), `jq`, `grep`, `awk`, `pushd/popd` shell builtins.
- Repository expectations per target directory: `PKGBUILD`, `.SRCINFO`, `LICENSE`, `LICENSES/0BSD.txt`.

## Integration Role
- Works as a reusable library function loaded by other devtools scripts.
- `setup.sh` imports this file and calls `pkgctl_license_check` after auto-configuration, making this the verification gate after setup.
- Supports multi-path checks and an implicit current-directory mode when run in a packaging directory.

## Risks and Edge Cases
- `jq` is used but not preflight-checked; missing `jq` causes lint pipeline failure path.
- `return` is used for many failures inside per-path loop, so one invalid package aborts the remaining targets instead of aggregating all results.
- `pkgbase` extraction is regex/awk-based on `.SRCINFO`; nonstandard formatting may break detection.
- If a provided path is not a directory, it is silently skipped.
- Verbose `reuse lint` re-run only occurs for single-target mode.

## Study Notes
- Compliance policy is strict: local `LICENSE` must match devtools-shipped Arch text exactly, not merely equivalent licensing intent.
- Exit code contract (0 compliant, 2 failure) is useful for CI scripting.
- This checker mixes policy checks and tool checks; any future extension should preserve deterministic exit semantics.
