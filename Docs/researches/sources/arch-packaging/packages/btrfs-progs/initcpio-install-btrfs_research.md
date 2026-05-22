# Research: sources/arch-packaging/packages/btrfs-progs/initcpio-install-btrfs

## Purpose
mkinitcpio install script defining what must be included in initramfs for Btrfs multi-device support.

## Important symbols/config
- `build()` adds kernel module `btrfs` and binaries `btrfs`, `btrfsck`.
- Calls `add_runscript` to bundle companion hook runtime script.
- `help()` explains this hook is needed for initramfs images that do not use udev.

## Dependencies
- mkinitcpio function API (`add_module`, `add_binary`, `add_runscript`).
- Companion runtime file `initcpio-hook-btrfs`.

## Integration role
Installation-time definition consumed by mkinitcpio; it equips early userspace with required components for device discovery/checking.

## Risks
- Hook utility depends on accurate assessment of udev availability; unnecessary inclusion increases image footprint.
- If binary names/paths change upstream, hook can silently become incomplete.

## Study notes
- This script is copied by `PKGBUILD` to `/usr/lib/initcpio/install/btrfs`.
