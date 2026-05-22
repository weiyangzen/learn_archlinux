# Research: sources/base-system/bash/lib/sh/oslib.c

## Purpose
Collection of fallback/compat system utilities absent on some Unix variants.

## Important symbols/config
Potentially defines, depending on feature tests:
- string: `strchr`, `strrchr`
- fd/process: `dup2`, `getdtablesize`, `killpg`
- memory: `bcopy`, `bzero`
- host/fs: `gethostname`, `mkfifo`
- limits: `getmaxgroups`, `getmaxchild`

Notable details:
- `dup2` fallback uses `fcntl(F_DUPFD)` and sets close-on-exec semantics via `SET_OPEN_ON_EXEC` comment/macro.
- `getmaxgroups` enforces floor `MIN_MAXGROUPS=32` (macOS workaround).

## Dependencies
- Broad platform syscalls and macros (`sysconf`, `ulimit`, `NOFILE`, etc.).

## Integration role
Backstops core shell operations so higher-level code can call stable interfaces regardless of libc completeness.

## Risks
- Some fallback semantics intentionally approximate native behavior.
- `dup2` close-on-exec handling comment appears opposite of typical expectations; worth cross-checking macro meaning.

## Study notes
This is a portability grab-bag module; each function’s inclusion is macro-gated.
