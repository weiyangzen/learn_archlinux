# Research: sources/base-system/bash/examples/loadables/cat.c

## Purpose
Minimal `cat` replacement builtin (no option parsing), optimized for avoiding process spawn overhead.

## Important Symbols/Config
- `cat_main` iterates file args (`-` maps to stdin), opening files and delegating to `fcopy`.
- `fcopy` loops `read`/`write` with direct stderr diagnostics and `QUIT` interruption checks.
- `cat_builtin` bridges `WORD_LIST` to argc/argv via `make_builtin_argv`.

## Dependencies
- POSIX fd APIs (`open`, `read`, `write`, `close`) and Bash signal/interrupt macro `QUIT`.

## Integration Role
Demonstrates wrapping classic command-style `main` logic inside Bash builtin adapter.

## Risks
- Partial write handling assumes `write` either fails or writes full buffer; no retry loop.
- Error messages are hardcoded and not internationalized.

## Study Notes
Good template for porting small Unix utilities into loadable builtins with minimal shell coupling.
