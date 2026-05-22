# Research: sources/arch-packaging/packages/gnupg/keyboxd.socket

## Purpose
Default keyboxd socket activation unit.

## Important Symbols/Config
- `ListenStream=%t/gnupg/S.keyboxd`
- `FileDescriptorName=std`
- secure modes (`0600`, `0700`).

## Dependencies
- `keyboxd.service` and systemd user socket target.

## Integration Role
Creates canonical public-key database IPC entry point.

## Risks
- FD naming/path must stay aligned with daemon supervised handling.

## Study Notes
- Mirrors style of gpg-agent primary socket with keyboxd-specific path.
