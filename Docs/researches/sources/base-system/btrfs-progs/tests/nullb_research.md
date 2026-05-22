# Research: sources/base-system/btrfs-progs/tests/nullb

## Purpose
Utility script to manage `null_blk` configfs devices for zoned-device testing.

## Important symbols/config
- Commands: `setup`, `create [-s size] [-z zonesize]`, `ls|list`, `rm|delete NAME`.
- Default settings: `SIZE=2048` MB, `ZONESIZE=256` MB, configfs path `/sys/kernel/config/nullb`.
- Internal helpers validate module/configfs availability and choose free device indices.
- `create` configures zoned + memory-backed device and prints `/dev/nullbX` path.

## Dependencies
- Root privileges, `modprobe`, configfs mount, null_blk kernel support, `/sys/kernel/config/nullb`.

## Integration role
Backend device provisioning tool consumed by zoned/nullb test helpers in `common`.

## Risks
- Index search is limited (`0..10`), constraining scale.
- Deletion requires exact nullb name and does not force unmount cleanup beyond informational output.

## Study notes
- Emits human-readable info plus final machine-usable device path line.
