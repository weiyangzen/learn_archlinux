# Research: sources/arch-packaging/packages/gnupg/0006-Add-systemd-support-for-keyboxd.patch

## Purpose
Add native supervised mode support to `keyboxd` so it can run under socket-activated systemd, analogous to other gnupg daemons.

## Important Symbols/Config
- New CLI option `--supervised` (`oSupervised`) in `kbx/keyboxd.c`.
- Adds `is_supervised` mode flow:
  - validate FD 3
  - avoid detach/socket removal
  - optional plain stderr log prefix behavior
  - module init + connection loop on inherited socket
- Alters shutdown condition to permit exit under supervised mode.

## Dependencies
- Unix-only logic (`!HAVE_W32_SYSTEM`), `fstat`, assuan sockets, signal mask restore path.

## Integration Role
Core enabling patch behind packaged `keyboxd*.service/socket` units.

## Risks
- Significant daemon lifecycle changes; FD/logging assumptions must match unit files precisely.
- Typo in error string (`validin`) indicates patch not upstream-polished.

## Study Notes
- Foundation patch later complemented by doc/unit sample patch `0021`.
