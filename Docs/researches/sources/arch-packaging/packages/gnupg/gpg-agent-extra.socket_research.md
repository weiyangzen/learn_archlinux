# Research: sources/arch-packaging/packages/gnupg/gpg-agent-extra.socket

## Purpose
Default restricted-function gpg-agent socket endpoint.

## Important Symbols/Config
- `ListenStream=%t/gnupg/S.gpg-agent.extra`
- `FileDescriptorName=extra`
- `Service=gpg-agent.service`

## Dependencies
- Shared gpg-agent supervised service.

## Integration Role
Implements reduced-capability channel (equivalent to `--extra-socket` behavior).

## Risks
- Users may misinterpret restrictions; policy depends on agent config as well as socket separation.

## Study Notes
- Installed/enabled alongside other socket flavors by packaging.
