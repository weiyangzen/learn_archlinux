# Research: sources/arch-packaging/archinstall/examples/disk_layouts-sample.json

## Purpose
Disk-layout sample focused on explicit partitioning and filesystem setup, including encrypted Btrfs root with subvolumes.

## Important Symbols / Config
- Device key `/dev/loop0` with `wipe: true`.
- Partition 1: FAT32 boot, `size: 513MB`, `start: 5MB`, `boot: true`.
- Partition 2: encrypted Btrfs root, `size: 100%`, `start: 518MB`.
- Btrfs subvolumes map:
  - `@home -> /home`
  - `@log -> /var/log`
  - `@pkgs -> /var/cache/pacman/pkg`

## Dependencies
Interpreted by disk layout parser/filesystem operation layer in archinstall.

## Integration Role
Reusable fixture for validating partition parser behavior and Btrfs subvolume mounting semantics.

## Risks
- Fully destructive (`wipe` on disk and partitions).
- Unit strings and offsets must align with parser expectations.
- Encryption settings here are partial; full key/password config must be provided elsewhere.

## Study Notes
Helpful example for combining encryption + Btrfs subvolume declaration in JSON form.
