# Research: sources/arch-packaging/packages/openssh/openssh.tmpfiles

## Purpose
Systemd tmpfiles specification for restoring baseline OpenSSH config files/directories.

## Important symbols/config
- `C` entries for key config files:
- `/etc/pam.d/sshd`
- `/etc/ssh/moduli`
- `/etc/ssh/ssh_config`
- `/etc/ssh/sshd_config`
- `/etc/ssh/sshd_config.d/99-archlinux.conf`
- `d` entries ensure presence of `/etc/ssh/ssh_config.d` and `/etc/ssh/sshd_config.d`.

## Dependencies
Works with systemd-tmpfiles and factory copies installed by `PKGBUILD`.

## Integration role
Supports file provisioning/reset workflows and ensures include-directory structure exists.

## Risks
- Copy semantics may overwrite expected admin state depending on invocation mode.
- Requires matching factory file installation to function correctly.

## Study notes
Critical counterpart to `/usr/share/factory` installation in package() stage.
