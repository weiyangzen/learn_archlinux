# Research: sources/arch-packaging/arch-install-scripts/genfstab.in

## Purpose
Generates fstab entries from currently mounted filesystems under a target root, including swap handling.

## Important Symbols/Config
- Includes helper library: `m4_include(fstab-helpers)`.
- Source identifier modes:
  - default path output
  - `-L`/`-U` shortcuts and `-t <TAG>` (`LABEL`, `UUID`, `PARTLABEL`, `PARTUUID`).
- Pseudofs filtering:
  - default excludes pseudofs (`-p` behavior), `-P` includes.
- Prefix filtering: `-f <filter>` restricts mountpoints.
- `write_source`: resolves labels/UUIDs via `lsblk`, emits informative comments.
- `optstring_apply_quirks` cleans/normalizes options:
  - removes `seclabel`, optionally `relatime` for unsupported fs,
  - btrfs `subvol` vs `subvolid` conflict resolution,
  - f2fs immutable option pruning,
  - vfat `codepage=cpNNN` normalization.
- Mount processing uses `findmnt -Recvruno SOURCE,TARGET,FSTYPE,OPTIONS,FSROOT`.
- Swap processing reads `/proc/swaps`, skips deleted file swaps and zram.

## Dependencies
- External tools: `findmnt`, `mountpoint`, `realpath`, `lsblk`, `awk`.
- Helper functions from `fstab-helpers`.

## Integration Role
Primary fstab generator in this suite; pairs with `pacstrap`/`arch-chroot` during installation workflows.

## Risks
- Assumes target root is an active mountpoint; exits otherwise.
- Runtime behavior tied to host mount namespace and kernel-provided metadata, so outputs vary by host environment.
- Bind-mount inference and FUSE type correction can fail on edge cases, potentially yielding inaccurate lines.

## Study Notes
- Emits comments with alternate identifiers to aid manual verification and recovery if preferred tags fail.
