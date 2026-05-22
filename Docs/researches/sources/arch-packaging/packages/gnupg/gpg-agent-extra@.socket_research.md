# Research: sources/arch-packaging/packages/gnupg/gpg-agent-extra@.socket

## Purpose
Templated restricted gpg-agent socket for per-homedir instances.

## Important Symbols/Config
- Validates `%f` path exists and writable.
- `ListenStream=%f/S.gpg-agent.extra`
- `FileDescriptorName=extra`
- `Service=gpg-agent@%i.service`

## Dependencies
- Template service and homedir instance mapping.

## Integration Role
Extends restricted-socket model into multi-instance deployments.

## Risks
- Same as standard template sockets: wrong `%f` can break isolation assumptions.

## Study Notes
- Security-oriented channel segmentation preserved in template form.
