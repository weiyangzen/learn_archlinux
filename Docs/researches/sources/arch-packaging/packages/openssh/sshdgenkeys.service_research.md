# Research: sources/arch-packaging/packages/openssh/sshdgenkeys.service

## Purpose
One-shot systemd unit to generate missing SSH host keys.

## Important symbols/config
- `ConditionPathExists=|!` checks for absence of each RSA/ECDSA/ED25519 private and public host key.
- `ExecStart=/usr/bin/ssh-keygen -A` generates all default host keys.
- `Type=oneshot`.
- Enabled via `WantedBy=multi-user.target`.

## Dependencies
Depends on `ssh-keygen` binary and writable `/etc/ssh`.

## Integration role
Bootstraps cryptographic identity before `sshd.service` or `sshd@.service` handles connections.

## Risks
- If conditions are bypassed but files are corrupted, service may skip regeneration.
- Key generation failure blocks downstream SSH availability.

## Study notes
Referenced explicitly by both daemon and template service units for startup ordering.
