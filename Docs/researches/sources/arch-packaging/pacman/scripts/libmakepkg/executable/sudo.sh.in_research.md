# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/sudo.sh.in

## Purpose
Warns (does not fail) when `sudo` is unavailable for privilege escalation in dependency/install operations.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_SUDO_SH`: include guard.
- `executable_functions+=('executable_sudo')`.
- `executable_sudo()`: active for `DEP_BIN`, `RMDEPS`, or `INSTALL` modes.
- If `PACMAN_AUTH` array is empty and `sudo` is absent, emits warning indicating fallback to `su`.

## Dependencies
- Source: `util/message.sh`.
- External binary: optional `sudo`.
- Related runtime config: `PACMAN_AUTH` command array.

## Integration role
Advisory check that shapes user expectations about authentication method, without blocking execution.

## Risks
- Assumes `su` fallback is viable; real usability depends on environment and account policy.
- Warning-only behavior may defer privilege escalation failures to later execution steps.

## Study notes
This module differs from most siblings by intentionally returning success even when preferred binary is missing.
