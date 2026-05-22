# Research: sources/arch-packaging/archiso/docs/README.transfer.rst

## Purpose
Documents practical methods to transfer generated Arch Linux ISO images to boot media, covering optical burn, direct isohybrid write, UEFI file-system transposition, and BIOS-manual formatting workflows.

## Important Symbols And Config
- ISO naming convention: `archlinux-YYYY.MM.DD-x86_64.iso`.
- Placeholders:
  - `<DEV-TARGET>` raw target device (for full-image writes / MBR install)
  - `<DEV-TARGET-N>` specific partition node
  - `<FS-LABEL>` filesystem label expected by boot parameters
- Core commands highlighted: `xorriso`, `dd`, `fdisk`, `mkfs.fat`/`mkfs.ext4`/`mkfs.ntfs`, `mount`, `bsdtar`, `extlinux`.
- BIOS manual path notes boot parameter coupling: `archisolabel=` and `archisobasedir=` must match deployment layout.

## Dependencies
- Requires standard Linux block/device tooling and filesystem utilities.
- BIOS manual syslinux path depends on syslinux MBR payloads (`/usr/lib/syslinux/bios/mbr.bin`, with note about `gptmbr.bin` for GPT legacy BIOS cases).
- UEFI transposition assumes an EFI-bootable FAT partition structure.

## Integration Role
- Operational companion to Archiso build documentation: once image artifacts exist, this doc provides deployment options by firmware mode and media constraints.
- Encodes the “quick path” (`dd` isohybrid) vs “customizable path” (extract and install bootloader) decision point.

## Risks And Footguns
- Destructive device operations (`dd`, repartitioning with `fdisk`) can erase unintended disks.
- UEFI-only and BIOS-only procedures are easy to mix incorrectly; wrong method leads to non-bootable media.
- Incorrect `<FS-LABEL>` or mismatch with kernel boot parameters can prevent runtime root discovery.
- Excluding wrong directories during `bsdtar` extraction can remove needed boot components.
- NTFS note indicates COW limitations; unsuitable choice may degrade Archiso runtime behavior.

## Study Notes
- Treat this as a runbook: identify firmware target first, then choose method.
- For repeatability, prefer device paths from `/dev/disk/by-id/` where possible to avoid transient naming.
- For diagnostics, inspect partition table + boot flags + installed bootloader artifacts before re-imaging.
