# Research: sources/base-system/bash/support/install-sh

## Purpose
Portable replacement for `install` command from GNU Automake ecosystem, supporting file install, directory creation, permissions/ownership, and copy-on-change logic.

## Important symbols/config
- Version marker: `scriptversion=2024-12-03.03`.
- Key options: `-d`, `-C`, `-g`, `-m`, `-o`, `-p`, `-s`, `-S`, `-t`, `-T`.
- Env-overridable tools: `CHGRPPROG`, `CHMODPROG`, `CHOWNPROG`, `CMPPROG`, `CPPROG`, `MKDIRPROG`, `MVPROG`, `RMPROG`, `STRIPPROG`.
- Robust behaviors:
  - POSIX `mkdir -p` capability probing with fallback slow path.
  - Temp-file install then atomic-ish rename/move.
  - Backup suffix support and `-C` content+metadata no-op optimization.

## Dependencies
- Standard Unix toolchain; behavior tuned around legacy/non-POSIX utilities.
- Shell trap handling for cleanup and signal exits.

## Integration role
Critical bootstrap/install primitive for autotools builds when system `install` is missing/incompatible.

## Risks
- Complex branching around mkdir/mv/rm edge cases; hard to reason about all platforms.
- Race-condition mitigation exists but still shell-script constrained.
- Ownership/perms operations depend on privileges and tool semantics.

## Study notes
- Upstream-maintained portability script; avoid local simplification.
- Valuable reference for secure temp-install patterns in pure shell.
