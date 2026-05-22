# Research: sources/arch-packaging/packages/btrfs-progs/initcpio-hook-btrfs

## Purpose
mkinitcpio runtime hook script to scan Btrfs devices during early boot.

## Important symbols/config
- Shebang: `#!/usr/bin/ash` for initramfs shell environment.
- Defines `run_hook()` that executes `btrfs device scan`.

## Dependencies
- Requires `btrfs` binary in initramfs image.
- Invoked by mkinitcpio hook mechanism.

## Integration role
Ensures multi-device Btrfs volumes are discovered before root mount in initramfs contexts lacking equivalent udev behavior.

## Risks
- If omitted where needed, multi-device arrays may not assemble at boot.
- Redundant when udev-based discovery is present; unnecessary hooks can increase initramfs complexity slightly.

## Study notes
- Paired with `initcpio-install-btrfs`, which injects binaries/modules and this runscript into the image.
