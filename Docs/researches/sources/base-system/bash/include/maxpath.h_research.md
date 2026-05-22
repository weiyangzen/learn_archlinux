# Research: sources/base-system/bash/include/maxpath.h

## Purpose
Normalizes `PATH_MAX` and `NAME_MAX` values across heterogeneous systems, layering multiple fallback sources and minimum defaults.

## Important Symbols / Config
- Include guard: `_MAXPATH_H_`.
- Pulls limits from `<limits.h>` and optionally `<sys/param.h>`.
- Fallback chains:
  - `PATH_MAX <- MAXPATHLEN <- _POSIX_PATH_MAX <- 1024`
  - `NAME_MAX <- MAXNAMLEN <- _POSIX_NAME_MAX <- 14`
- Enforces `PATH_MAX >= 1024`.

## Dependencies
- `HAVE_LIMITS_H`, `HAVE_SYS_PARAM_H` configure flags.
- System constants (`MAXPATHLEN`, `MAXNAMLEN`, POSIX constants).

## Integration Role
Prevents path-buffer sizing code from depending on inconsistent libc/header definitions.

## Risks
- Hard floor of 1024 may still be insufficient for some real path environments.
- Compile-time constants cannot reflect dynamic per-filesystem limits.

## Study Notes
- Header favors conservative portability over exact runtime limit fidelity.
