# Research: sources/base-system/bash/include/timer.h

## Purpose
Declares shell timer state structure and timer operation APIs used by `lib/sh/timers.c`.

## Important Symbols / Config
- Includes `config.h` (conditional) and `bashjmp.h`.
- Core struct: `sh_timer` with fields:
  - timeout `struct timeval tmout`
  - `fd`, `flags`, `alrmflag`
  - signal handlers `alrm_handler`, `old_handler`
  - jump env `procenv_t jmpenv`
  - optional timeout callback `tm_handler`
  - generic `data` pointer
- Flag bits:
  - Mode bits: `SHTIMER_ALARM`, `SHTIMER_SELECT`, `SHTIMER_LONGJMP`
  - State bits: `SHTIMER_SIGSET`, `SHTIMER_ALRMSET`
- API declarations: alloc/dispose/reset/set/unset/check/select/alarm operations.

## Dependencies
- Depends on types from `bashjmp.h` and time types from included platform headers.

## Integration Role
Primary interface for alarm/select-based timeout handling and timeout-triggered control-flow unwinding.

## Risks
- Combines signals, fd waiting, and longjmp paths; misuse can produce hard-to-debug reentrancy/control-flow issues.
- Callback and signal handler lifecycle needs strict cleanup discipline.

## Study Notes
- The struct is designed for both synchronous polling (`select`) and asynchronous signal alarm modes.
