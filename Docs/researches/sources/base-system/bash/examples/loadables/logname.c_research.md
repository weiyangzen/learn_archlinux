# Research: sources/base-system/bash/examples/loadables/logname.c

## Purpose
Minimal `logname` builtin printing login name from `getlogin()`.

## Important Symbols/Config
- Enforces no-option usage via `no_options`.
- Errors when `getlogin` fails.

## Dependencies
- libc `getlogin`, Bash error/usage helpers.

## Integration Role
Very small process-free utility builtin.

## Risks
- `getlogin()` can fail in many non-login-session contexts; fallback strategies are not implemented.

## Study Notes
Simple baseline for no-argument utility builtins.
