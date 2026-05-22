# Research: `sources/base-system/bash/support/printenv.sh`

## Purpose
Shell fallback implementation of `printenv`: prints all environment (`env`) or one variable by name.

## Important Symbols / Config
- Control flow:
- `argc == 0`: run `env`.
- Else: `eval` test for unset variable, return 1 when missing.
- Else: `eval echo \$$1` to print the variable value.
- Exit codes mirror C helper (`0` found, `1` missing).

## Dependencies
- POSIX shell builtins, `env`, and `eval` expansion semantics.

## Integration Role
Portable fallback script for systems where compiling/running the C helper is undesirable.

## Risks
- Uses `eval` on user-supplied variable name; acceptable for trusted build tooling, unsafe for untrusted input.
- Variable-name validation is absent.

## Study Notes
- Tiny script, but behavior is intentionally parallel to `printenv.c` for predictable test/build usage.
