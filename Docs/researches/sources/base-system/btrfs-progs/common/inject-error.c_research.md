# Research: sources/base-system/btrfs-progs/common/inject-error.c

- Purpose: Optional test-time error injection framework controlled by build flag and environment variable.
- Important symbols/config: Under `INJECT`, `inject_error(cookie)` -> `__inject_error`; activation by `INJECT=<cookie>` env; `cookie==0` always injects for smoke testing.
- Dependencies: `inject-error.h`, libc env/stdio conversion functions.
- Integration role: Enables deterministic fault-path testing without invasive instrumentation.
- Risks: Should never be enabled in production builds unintentionally; environment-triggered behavior can surprise test harnesses if inherited.
- Study notes: Includes optional `DEMO` main program for standalone behavior demonstration.
