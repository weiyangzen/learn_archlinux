# Research: sources/arch-packaging/packages/gnupg/gpg-agent-ssh@.socket

## Purpose
Templated SSH emulation socket for homedir-specific gpg-agent instances.

## Important Symbols/Config
- `%f` existence/writeability guards.
- `ListenStream=%f/S.gpg-agent.ssh`
- `FileDescriptorName=ssh`
- `Service=gpg-agent@%i.service`

## Dependencies
- Template service + per-instance homedir.

## Integration Role
Enables isolated SSH agent endpoints for multiple gnupg homes.

## Risks
- SSH tooling must point at correct instance socket to avoid auth confusion.

## Study Notes
- Parallel structure with `browser` and `extra` template sockets.
