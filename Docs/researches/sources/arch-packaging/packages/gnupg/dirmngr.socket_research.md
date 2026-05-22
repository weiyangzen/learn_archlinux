# Research: sources/arch-packaging/packages/gnupg/dirmngr.socket

## Purpose
Default user socket activation point for `dirmngr`.

## Important Symbols/Config
- `ListenStream=%t/gnupg/S.dirmngr`
- `SocketMode=0600`, `DirectoryMode=0700`

## Dependencies
- `dirmngr.service` and systemd user `sockets.target` enablement.

## Integration Role
Creates private per-user IPC endpoint for on-demand daemon launch.

## Risks
- Incorrect runtime dir permissions can block access or weaken confidentiality.

## Study Notes
- Path aligns with GnuPG conventional socket naming.
