# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/mkinitcpio.conf.d/archiso.conf

## Purpose
Defines the mkinitcpio hook chain for the ArchISO baseline airootfs, controlling which initramfs runtime components are embedded and in what order.

## Important Symbols / Config
- `HOOKS=(base udev modconf archiso block filesystems)`
- `base`: core initramfs userspace and boot scaffolding.
- `udev`: device discovery and node population during early boot.
- `modconf`: module configuration loading from `modprobe.d`.
- `archiso`: ArchISO-specific boot logic required by live media boot paths.
- `block`: block device handling for storage-backed root discovery.
- `filesystems`: filesystem modules and mount support for final root handoff.

## Dependencies
- Consumed by `mkinitcpio` in environments where this drop-in is loaded.
- Requires corresponding mkinitcpio hook scripts/install files for each listed hook (especially `archiso`) to exist in the build/runtime context.
- Depends on kernel modules/userspace included by mkinitcpio presets and ArchISO packaging.

## Integration Role
This file is a narrow but critical baseline override in the ArchISO config tree. It aligns initramfs behavior with live-image boot expectations by explicitly including `archiso` in the hook sequence between generic module/device setup and root filesystem mounting.

## Risks
- Removing or reordering hooks can break live boot detection, module loading, or root mount timing.
- Omission of `archiso` can produce non-bootable ISO images even when generic Arch initramfs still builds.
- Hook list is minimal; hardware or storage edge cases may require extra hooks in downstream variants.

## Study Notes
- File is intentionally compact (single-line policy declaration).
- Best read together with ArchISO mkinitcpio preset usage and any higher-priority mkinitcpio config fragments to confirm effective final hook order.
