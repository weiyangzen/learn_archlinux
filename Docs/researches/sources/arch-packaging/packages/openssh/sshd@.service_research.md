# Research: sources/arch-packaging/packages/openssh/sshd@.service

## Purpose
Per-connection socket-activated `sshd` template service, customized for Arch/systemd generator behavior.

## Important symbols/config
- Header comment states file exists to prevent `systemd-ssh-generator` from auto-creating a default template.
- Ordering/wants mirror normal daemon unit with `sshdgenkeys.service` and `ssh-access.target`.
- `ExecStart=-/usr/bin/sshd -i -o "AuthorizedKeysFile ${CREDENTIALS_DIRECTORY}/ssh.ephemeral-authorized_keys-all .ssh/authorized_keys"`.
- `ImportCredential=ssh.ephemeral-authorized_keys-all` enables credential-based ephemeral authorized keys.
- `StandardInput=socket` confirms inetd/socket-activated mode.

## Dependencies
Depends on systemd socket activation stack, optional credentials injection, and host keys via `sshdgenkeys.service`.

## Integration role
Supports connection-scoped SSH service model and integration with systemd credential delivery.

## Risks
- Misconfigured credentials path/import can alter authorized-key lookup behavior.
- Leading `-` in `ExecStart` suppresses failure impact; can hide startup problems.

## Study notes
This template is intentionally non-upstream-default to integrate with Arch service orchestration.
