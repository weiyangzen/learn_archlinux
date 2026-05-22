# Research: sources/arch-packaging/packages/openssh/sshd.service

## Purpose
Systemd system service unit for the long-running OpenSSH daemon.

## Important symbols/config
- Ordering: `After=network.target sshdgenkeys.service`, `Before=ssh-access.target`.
- Relationship: `Wants=sshdgenkeys.service ssh-access.target`.
- Runtime: `ExecStart=/usr/bin/sshd -D`, `Type=notify-reload`, `KillMode=process`, `Restart=always`.
- Installation target: `multi-user.target`.

## Dependencies
Depends on generated host keys (`sshdgenkeys.service`) and network availability.

## Integration role
Primary daemon mode for host SSH access in traditional always-on service deployments.

## Risks
- `Restart=always` can create crash loops if configuration is invalid.
- Starting before keys exist is mitigated but still dependent on keygen service success.

## Study notes
Pacman post-upgrade hook may restart this unit automatically.
