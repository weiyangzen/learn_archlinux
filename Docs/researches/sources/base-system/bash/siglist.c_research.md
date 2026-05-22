# Research: sources/base-system/bash/siglist.c

## Purpose
Provides fallback implementation of `sys_siglist` and `initialize_siglist()` for systems without native `sys_siglist`/`strsignal`.

## Important symbols/config
- Compiled only when `!HAVE_SYS_SIGLIST && !HAVE_UNDER_SYS_SIGLIST && !HAVE_STRSIGNAL`.
- Global: `char *sys_siglist[NSIG]`.
- `initialize_siglist()` fills known signal descriptions and synthesizes `"Unknown Signal #<n>"` entries for unset slots.

## Dependencies
- Uses `command.h`/`general.h` helpers (`xmalloc`, integer length bounds) and gettext `_()` translation wrappers.
- Includes `trap.h` for `NSIG` fallback when needed.

## Integration role
- Supports signal-name reporting and diagnostics when libc facilities are absent.

## Risks
- Static mapping quality depends on compile-time signal macro availability.
- Allocated fallback strings persist for process lifetime.

## Study notes
- Includes numerous platform-specific signal names (`SIGDANGER`, `SIGMIGRATE`, `SIGINFO`, etc.) guarded by `#if defined`.
