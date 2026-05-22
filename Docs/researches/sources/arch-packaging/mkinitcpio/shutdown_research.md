# Research: sources/arch-packaging/mkinitcpio/shutdown

## Purpose
Initramfs shutdown/kexec helper script to unmount and tear down stacked block devices cleanly before final power action.

## Important symbols/config
- Device teardown functions:
  - `stop_device` handles `crypt`, `lvm/dm`, `raid`, `dmraid` cases.
  - `disassemble` recursively processes holder chains.
- Runtime actions:
  - Removes `/run/udev` to avoid libdevmapper udev interaction issues.
  - Optionally copies `kexec` binary from old root if missing.
  - `umount --recursive /oldroot`, detach loops, disassemble stacks, then `poweroff|halt|shutdown` or `kexec -e`/`reboot -f` fallback.

## Dependencies
- Requires `lsblk`, `cryptsetup`, `dmsetup`, `mdadm`, `dmraid`, `losetup`, and basic reboot utilities in shutdown image.

## Integration role
- Supports soft reboot/kexec and clean teardown path for complex storage topologies from initramfs context.

## Risks
- Failure to stop arrays or DM devices can force dirty recovery/rebuild next boot.
- Assumes availability of teardown binaries; missing tools reduce cleanup quality.

## Study notes
- Complements systemd shutdown hook work noted in changelog; critical for advanced root stacks.
