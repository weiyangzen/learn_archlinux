# Research: sources/base-system/bash/include/filecntl.h

## Purpose
Provides portable fd-control helpers for close-on-exec and nonblocking flags, plus platform-neutral defaults for text/binary open flags.

## Important Symbols / Config
- Include guard: `_FILECNTL_H_`.
- `FD_CLOEXEC` fallback to `1`; `FD_NCLOEXEC` set to `0`.
- Macros:
  - `SET_CLOSE_ON_EXEC(fd)`
  - `SET_OPEN_ON_EXEC(fd)`
- `O_NONBLOCK` fallback from `O_NDELAY`, else `0`.
- Defines `O_BINARY` and `O_TEXT` as `0` when absent.

## Dependencies
- Includes `<fcntl.h>`.
- Depends on host constants/macros availability.

## Integration Role
Central shim for process-spawning and descriptor hygiene code paths, preventing descriptor leakage across `exec` and smoothing nonblocking open behavior.

## Risks
- Macro wrappers return raw `fcntl` result and do not enforce error handling.
- Setting `O_NONBLOCK` to `0` on unsupported hosts can silently disable intended behavior.

## Study Notes
- The explicit `O_BINARY`/`O_TEXT` zeroing avoids pervasive platform conditionals elsewhere.
