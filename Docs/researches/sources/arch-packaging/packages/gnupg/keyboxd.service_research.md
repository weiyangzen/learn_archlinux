# Research: sources/arch-packaging/packages/gnupg/keyboxd.service

## Purpose
Systemd user service unit for supervised keyboxd public-key database daemon.

## Important Symbols/Config
- `ExecStart=/usr/lib/gnupg/keyboxd --supervised`
- `ExecReload=/usr/bin/gpgconf --reload keyboxd`
- `Requires=keyboxd.socket`

## Dependencies
- Keyboxd supervised-mode support (from downstream patching).

## Integration Role
Process runner for socket-activated keyboxd in user session.

## Risks
- Binary path under `/usr/lib/gnupg` must match package install layout.

## Study Notes
- Complements newly introduced keyboxd socket units and manpage.
