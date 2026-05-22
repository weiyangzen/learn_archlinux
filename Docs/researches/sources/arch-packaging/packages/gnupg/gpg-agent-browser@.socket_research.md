# Research: sources/arch-packaging/packages/gnupg/gpg-agent-browser@.socket

## Purpose
Templated browser-access socket for homedir-specific gpg-agent instances.

## Important Symbols/Config
- Path checks on `%f`.
- `ListenStream=%f/S.gpg-agent.browser`
- `FileDescriptorName=browser`
- `Service=gpg-agent@%i.service`

## Dependencies
- Instance service and writable homedir.

## Integration Role
Provides browser channel in multi-profile/systemd-template deployments.

## Risks
- Browser-facing endpoint increases importance of strict filesystem permissions.

## Study Notes
- Pattern mirrors non-template browser socket with instance indirection.
