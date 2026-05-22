# Research: sources/base-system/btrfs-progs/Documentation/ch-swapfile.rst

## Purpose
Defines Btrfs swapfile support constraints, operational impacts, creation methods, hibernation mapping, and troubleshooting.

## Important symbols/config
- Preconditions: active swapfile requires preallocated, `NODATACOW` file; effective single-device/single-data-profile constraints.
- Operational impact list: balance/scrub skip impacted block groups; resize/device ops conditional.
- Tooling: `btrfs filesystem mkswapfile` (6.1+), `btrfs inspect-internal map-swapfile` for resume offset.
- Snapshot rule: subvolume with active swapfile cannot be snapshotted.

## Dependencies
- Kernel swap subsystem expectations (stable block mappings) and Btrfs extent relocation behavior.
- Integrates with `/etc/fstab`, `/proc/swaps`, `/sys/power/resume_offset`, and system logs.

## Integration role
- Critical guardrail doc for combining VM/swap behavior with CoW filesystem maintenance.

## Risks
- Active swapfiles reduce effectiveness of integrity and space-management operations.
- Root filesystem swapfiles can magnify maintenance blind spots beyond swapfile size.
- Resume offset confusion (not `filefrag` physical output) can break hibernation.

## Study notes
- Prefer dedicated swap partition/device for simpler operations where possible.
- If using swapfile, automate compliance checks before activation.
- Track kernel warnings (`dmesg`/`journalctl`) during failures; userspace error text is generic.
