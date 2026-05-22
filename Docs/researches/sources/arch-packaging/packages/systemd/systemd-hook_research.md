# Research: sources/arch-packaging/packages/systemd/systemd-hook

## Purpose
Shared ALPM post-transaction dispatcher script used by multiple `.hook` files.

## Important symbols/config
- Guard helpers: `skip_chrooted`, `systemd_live`, `udevd_live` prevent unsafe operations in chroots or non-booted roots.
- Operation switch supports: `binfmt`, `catalog`, `daemon-reload-system`, `daemon-reload-user`, `hwdb`, `sysctl`, `sysusers`, `tmpfiles`, `update`, `udev-reload`, `enqueue-marked`, `reload`, `restart`.
- `udev-reload` includes optional global device retrigger unless `/etc/systemd/do-not-udevadm-trigger-on-update` exists.

## Dependencies
- Uses `systemd-detect-virt`, `systemd-notify`, `systemctl`, `journalctl`, `systemd-*` utilities, `udevadm`, and filesystem state checks.

## Integration role
- Centralizes hook behavior and safety checks so individual hook files remain declarative.

## Risks
- Any bug here affects many package triggers at once.
- Reliance on runtime state means behavior differs between live root, chroot, and offline image builds.

## Study notes
- Also exposes generic `reload`/`restart` subcommands for other packages to reuse.
