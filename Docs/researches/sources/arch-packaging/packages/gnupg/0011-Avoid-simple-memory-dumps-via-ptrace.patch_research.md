# Research: sources/arch-packaging/packages/gnupg/0011-Avoid-simple-memory-dumps-via-ptrace.patch

## Purpose
Reduce easy memory-dump attacks by disabling process dumpability/ptrace attach on Linux for sensitive daemons.

## Important Symbols/Config
- Adds `prctl(PR_SET_DUMPABLE, 0)` guarded by `HAVE_PRCTL && PR_SET_DUMPABLE` in:
  - `agent/gpg-agent.c`
  - `scd/scdaemon.c`
- `configure.ac` updated to detect `prctl`.

## Dependencies
- Linux `sys/prctl.h`; no effect on unsupported platforms.

## Integration Role
Hardening patch to protect in-memory secrets without setgid mechanisms.

## Risks
- Makes normal user-space live debugging harder.
- Partial mitigation only; not complete memory attack prevention.

## Study Notes
- Security/usability tradeoff explicitly acknowledged in patch message.
