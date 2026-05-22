# Research: `sources/base-system/bash/support/rlvers.sh`

## Purpose
Determines installed Readline library version by compiling/running a tiny C probe against configured include/lib directories.

## Important Symbols / Config
- Options: `-C` compiler, `-I` include dir, `-L` lib dir, `-T` termcap lib flags, `-v` verbose.
- Defaults: `CC=cc`, `RL_LIBDIR=/usr/local/lib`, `RL_INCDIR=/usr/local/include`, `TERMCAP_LIB=-ltermcap`.
- Probe symbol: `rl_library_version`.
- Fallback path: if `${RL_LIBDIR}/rlversion` exists, execute it directly.

## Dependencies
- Toolchain (`cc` + linker), temporary directory creation, shell utilities (`mkdir`, `chmod`, traps).
- Runtime linkage to `-lreadline` plus terminal capability library.

## Integration Role
Build-time/readiness helper for Bash+Readline coupling; allows scripts to branch by detected Readline version.

## Risks
- Temporary directory strategy (`$TMPDIR/rlvers`) can fail if stale path exists.
- Probe returns `0` on compile/link errors, which may mask root causes unless `-v` is used.

## Study Notes
- Includes cleanup trap for generated files and directory.
- Behavior is intentionally conservative: unknown/empty version resolves to `0`.
