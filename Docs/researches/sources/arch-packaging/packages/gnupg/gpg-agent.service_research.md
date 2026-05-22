# Research: sources/arch-packaging/packages/gnupg/gpg-agent.service

## Purpose
Core systemd user service unit for supervised `gpg-agent`.

## Important Symbols/Config
- `ExecStart=/usr/bin/gpg-agent --supervised`
- `ExecReload=/usr/bin/gpgconf --reload gpg-agent`
- `Requires=gpg-agent.socket`

## Dependencies
- Base gpg-agent socket and `gpgconf`.

## Integration Role
Process host for all gpg-agent socket variants (std/browser/extra/ssh).

## Risks
- Service assumptions must stay synchronized with socket `FileDescriptorName` mapping.

## Study Notes
- Single service shared by multiple specialized sockets.
