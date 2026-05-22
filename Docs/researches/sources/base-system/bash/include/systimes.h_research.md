# Research: sources/base-system/bash/include/systimes.h

## Purpose
Wraps process CPU-time accounting interfaces, providing fallback `struct tms` and `times()` declaration if `<sys/times.h>` is absent.

## Important Symbols / Config
- Include guard: `_BASH_SYSTIMES_H`.
- Preferred path: include `<sys/times.h>` when `HAVE_SYS_TIMES_H`.
- Fallback path defines:
  - `struct tms { tms_utime, tms_stime, tms_cutime, tms_cstime }`
  - `extern clock_t times(struct tms *buffer);`

## Dependencies
- Uses `stdc.h` in fallback branch for compatibility types/macros.
- Requires `clock_t` from compilation context.

## Integration Role
Supports shell timing/accounting builtins and internal performance measurements on older systems.

## Risks
- Fallback behavior may not perfectly match host kernel semantics in rare nonstandard environments.

## Study Notes
- Comments note Bash emulation may use epoch-based elapsed fallback semantics.
