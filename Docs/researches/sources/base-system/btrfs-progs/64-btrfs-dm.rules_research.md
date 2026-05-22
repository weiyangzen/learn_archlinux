# Research: sources/base-system/btrfs-progs/64-btrfs-dm.rules

## Purpose
Udev rule for Btrfs on device-mapper devices; notifies btrfs built-in helper once mapper name exists.

## Important Symbols/Config
- Guards: `SUBSYSTEM==block`, `KERNEL==dm-*`, `ACTION add|change`, `ID_FS_TYPE==btrfs`.
- Action: `RUN{builtin}+="btrfs ready /dev/mapper/$env{DM_NAME}"` when `DM_NAME` exists.

## Dependencies
- Requires udev and btrfs builtin helper support.
- Relies on `/dev/mapper/<name>` symlink creation timing.

## Integration Role
Improves mount/device naming consistency so user-facing paths in `/proc/mounts` and tools are friendly.

## Risks
- If trigger conditions miss a device event, friendly naming propagation may not occur.

## Study Notes
This is operational glue between device-mapper naming and btrfs userspace device readiness.
