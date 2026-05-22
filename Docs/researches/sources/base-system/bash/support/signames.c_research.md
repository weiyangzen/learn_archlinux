# Research: `sources/base-system/bash/support/signames.c`

## Purpose
Builds the `signal_names[]` table used by Bash for trap/signal name mapping, including portable aliases and synthetic names for unknown slots.

## Important Symbols / Config
- Core constants:
- `NSIG` fallback (`64`) when undefined.
- `LASTSIG = NSIG+2` for pseudo-signals `DEBUG`, `ERR`, `RETURN`.
- Storage: `char *signal_names[2 * (LASTSIG)]`.
- Main routine: `initialize_signames()`.
- Real-time handling:
- Supports `SIGRTMIN`/`SIGRTMAX` generation (`SIGRTMIN+n`, `SIGRTMAX-n`).
- Caps expansions with `RTLIM` safeguard.
- Platform conditionals include AIX/Solaris/Linux/FreeBSD/zOS and common POSIX signals.
- Fallback fill: undefined entries become `SIGJUNK(<n>)` via `malloc`+`sprintf`.

## Dependencies
- `config.h`, `<signal.h>`, `<stdlib.h>`, `<stdio.h>`.
- Optional `BUILDTOOL` diagnostics via external `progname`.

## Integration Role
Foundational mapping layer for Bash trap reporting/parsing across heterogeneous Unix signal catalogs.

## Risks
- Dynamic allocations are lightly checked; failures leave some entries null.
- Heavy compile-time conditionality means behavior varies significantly by platform headers.
- Assumptions around RT signal ranges require configure guards (`UNUSABLE_RT_SIGNALS`).

## Study Notes
- Alias ordering is deliberate so preferred names overwrite less common aliases.
- Pseudo-signals are appended after `NSIG`, matching Bash trap semantics.
