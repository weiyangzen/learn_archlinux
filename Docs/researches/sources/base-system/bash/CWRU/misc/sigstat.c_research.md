# Research: sources/base-system/bash/CWRU/misc/sigstat.c

## Purpose
Detailed signal-status reporter that prints whether a signal is blocked and whether its handler is default, ignored, or custom.

## Important symbols/config
- Global map: `static char *signames[NSIG];` filled by `init_signames()`.
- Program label extraction via `strrchr(argv[0], '/')`.
- `main` behavior:
- No args: iterate all signals `1..NSIG-1`.
- With args: parse each argument via `atoi` and inspect that signal.
- `sigstat(int sig)`:
- Range-checks signal index.
- Reads process mask with `sigprocmask(SIG_BLOCK, NULL, &oset)` and tests using `sigismember`.
- Reads disposition with `sigaction(sig, NULL, &oact)`.
- Prints one of: blocked, ignored, defaulted, trapped.
- `init_signames()` assigns names conditionally for many platform-specific signal macros, then allocates fallback labels (`"signal %d"`) for unnamed slots.

## Dependencies
- Headers: `<sys/types.h>`, `<signal.h>`, `<stdio.h>`, `<string.h>`, `<unistd.h>`, `<stdlib.h>`.
- APIs: `sigaction`, `sigprocmask`, `sigemptyset`, `sigismember`, `malloc`, `sprintf`, `bzero`.

## Integration role
Portable debugging utility for bash signal behavior across UNIX variants, with broader visibility than `sigs.c` because it checks both mask state and disposition.

## Risks
- Uses legacy constructs (`bzero`, K&R function declarations, unchecked `malloc`).
- `atoi` parsing and minimal validation can accept invalid user input.
- Reports custom handlers generically as `trapped (?)`, without handler identity.
- Potential memory leak from allocated fallback names (acceptable for short-lived CLI tool).

## Study notes
- Good reference for cross-platform signal macro coverage in historical bash code.
- Demonstrates non-destructive disposition inspection via `sigaction(..., NULL, ...)`.
