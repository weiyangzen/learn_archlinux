# Research: sources/arch-packaging/packages/openssh/70-openssh-restart-sshd.hook

## Purpose
Pacman ALPM hook to restart `sshd.service` after OpenSSH package upgrades.

## Important symbols/config
- Trigger scope: `Operation = Upgrade`, `Type = Package`, `Target = openssh`.
- Action timing: `When = PostTransaction`.
- Action command: `/usr/share/libalpm/scripts/systemd-hook restart sshd.service`.

## Dependencies
Depends on libalpm hook execution and Arch `systemd-hook` helper script.

## Integration role
Applies upgraded daemon binaries/configs immediately for hosts already running SSH daemon.

## Risks
- Automatic restart can interrupt active sessions or fail on invalid config.
- Hook only fires on package upgrade, not on manual config edits.

## Study notes
Operationally important for service lifecycle; pair with config validation workflows.
