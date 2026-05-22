# Research: sources/arch-packaging/packages/openssh/99-archlinux.conf

## Purpose
Arch-specific default drop-in for `sshd_config.d`.

## Important symbols/config
- `KbdInteractiveAuthentication no`
- `UsePAM yes`
- `PrintMotd no`

## Dependencies
Consumed by `sshd` include mechanism (`/etc/ssh/sshd_config.d/*.conf`) injected by packaging.

## Integration role
Provides distro opinionated defaults without patching upstream main `sshd_config` heavily.

## Risks
- Can be overridden by later drop-ins; ordering matters.
- Authentication behavior changes if admins rely on keyboard-interactive methods.

## Study notes
Installed both as live config and factory baseline via `PKGBUILD`.
