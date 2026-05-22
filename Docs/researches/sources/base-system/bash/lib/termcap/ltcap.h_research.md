# Research: sources/base-system/bash/lib/termcap/ltcap.h

## Purpose
Internal termcap header with small portability and configuration shims used by the local termcap sources.

## Important Symbols / Config
- Include guard: `_LTCAP_H_`.
- `__private_extern__` is defined to empty on non-Apple platforms.
- `MAX_TGETENT_BUFSIZ` default constant set to `2048` unless pre-defined.

## Dependencies
- No external includes; meant to be included by `termcap.c` and `tparam.c`.

## Integration Role
Provides cross-platform symbol-visibility macro normalization and a default size constant for callers/builds that reference termcap buffer sizing.

## Risks
- `__private_extern__` behavior depends on platform/compiler conventions; visibility expectations may diverge on modern toolchains.
- Header is intentionally minimal, so compatibility decisions are pushed into C files and build flags.

## Study Notes
- The file is strictly local plumbing, not the public API (`termcap.h` is public-facing).
