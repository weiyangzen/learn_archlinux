# Research: sources/base-system/bash/CWRU/misc/sigs.c

## Purpose
Signal-disposition probe that prints which signals are currently ignored or custom-caught by the running process.

## Important symbols/config
- External table: `extern const char * const sys_siglist[];` for human-readable names.
- Handler type alias: `typedef void sighandler();`.
- Core loop: for `i = 1; i < NSIG; i++`:
- Calls `signal(i, SIG_DFL)` to fetch prior disposition while resetting to default.
- Prints `ignored` when prior handler is `SIG_IGN`.
- Prints `caught` for non-default, non-ignored handlers.

## Dependencies
- Headers: `<signal.h>`, `<stdio.h>`, `<stdlib.h>`.
- Runtime symbols: `NSIG`, `signal`, `SIG_DFL`, `SIG_IGN`, `sys_siglist`.

## Integration role
Quick diagnostic for shell developers to inspect altered signal state (from startup files, parent processes, job control experiments, etc.).

## Risks
- Side effects: it resets signal dispositions to default as it probes.
- `sys_siglist` availability is platform-dependent.
- Using `signal()` semantics can vary by platform compared with `sigaction()`.

## Study notes
- Should be treated as destructive introspection.
- Best used in disposable test processes, not long-lived sessions.
