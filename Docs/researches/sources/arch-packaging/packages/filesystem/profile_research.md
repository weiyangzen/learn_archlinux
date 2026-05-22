# Research: sources/arch-packaging/packages/filesystem/profile

## Purpose
System-wide Bourne-compatible login profile (`/etc/profile`).

## Important symbols/config
- Defines `append_path()` helper to idempotently extend `PATH`.
- Ensures default path includes `/usr/local/sbin`, `/usr/local/bin`, `/usr/bin`.
- Sources readable `/etc/profile.d/*.sh` snippets.
- Unsets `GLOBSORT`, helper function, `TERMCAP`, `MANPATH`.
- Conditionally sources `/etc/bash.bashrc` for interactive non-POSIX bash sessions.

## Dependencies
- Shell login initialization across sh-compatible shells and bash.
- Integrates with `locale.sh` via profile.d loading.

## Integration role
Core environment bootstrap for interactive sessions.

## Risks
- PATH/order mistakes can alter command resolution or security posture.
- Sourcing broad profile.d glob means broken snippets affect all logins.

## Study notes
- Explicit deterministic-order concern documented around `GLOBSORT`.
