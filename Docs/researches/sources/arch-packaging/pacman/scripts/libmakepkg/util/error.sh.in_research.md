# Research: `error.sh.in`

## Purpose
Defines standardized makepkg/libmakepkg exit/error codes as shell globals.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_UTIL_ERROR_SH` prevents duplicate sourcing.
- Constants include:
  - `E_OK=0`, `E_FAIL=1`, `E_CONFIG_ERROR=2`, `E_INVALID_OPTION=3`, `E_USER_FUNCTION_FAILED=4`, ...
  - Extended codes such as `E_PRETTY_BAD_PRIVACY=16`, `E_NOT_A_CLONE_OF=17`.

## Dependencies
- None besides Bash.

## Integration Role
Shared numeric contract across utility modules and top-level makepkg scripts for consistent process termination semantics.

## Risks
- Global constants can be overwritten by accidental reassignment in callers (not readonly here).
- Adding/removing codes requires synchronization with consumers and documentation.

## Study Notes
- The file is pure data declarations; no functions.
- Intended to be sourced early by modules that may `exit` with structured status.
