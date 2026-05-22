# Research: sources/arch-packaging/mkinitcpio/udev/69-dm-lvm.rules

## Purpose
This rule orchestrates LVM physical volume auto-discovery and activation in udev events. It limits scanning to validated LVM PV devices and conditionally triggers `lvm pvscan` in background for supported event/device states.

## Important Symbols / Config
- Global exits:
  - `SUBSYSTEM!="block"` -> `lvm_end`
  - `ENV{DM_UDEV_DISABLE_OTHER_RULES_FLAG}=="1"` -> `lvm_end`
  - `ENV{ID_FS_TYPE}!="LVM2_member"` -> `lvm_end`
  - `ENV{DM_MULTIPATH_DEVICE_PATH}=="1"` -> `lvm_end`
  - `ACTION=="remove"` -> `lvm_end`
- PV identity symlink:
  - `SYMLINK+="disk/by-id/lvm-pv-uuid-$env{ID_FS_UUID_ENC}"`
- Device-specific gating before scan:
  - DM devices: require `DM_UDEV_PRIMARY_SOURCE_FLAG==1` and `DM_ACTIVATION==1`.
  - MD devices: tracks activation with `LVM_MD_PV_ACTIVATED` from udev db; allows specific `add`/`change` paths and md partition add events.
  - Loop devices: tracks activation with `LVM_LOOP_PV_ACTIVATED`; scans after backing file presence.
  - Generic fallback: only `ACTION=="add"` reaches scan.
- Scan action:
  - `RUN+="/usr/bin/lvm pvscan --background --cache --activate ay --major $major --minor $minor"`
  - Sets `ENV{LVM_SCANNED}="1"`.
- Unused branch in this file path:
  - `LABEL="lvm_direct_vgchange"` includes optional `vgchange` command but has no incoming jump in current content.

## Dependencies
- Requires prior blkid evaluation to set `ID_FS_TYPE=LVM2_member` and `ID_FS_UUID_ENC`.
- Depends on LVM userspace binary at `/usr/bin/lvm`.
- Relies on udev database import/export semantics (`IMPORT{db}`, env flags).
- Interacts with device-mapper (DM), mdraid, and loop device state files (`md/array_state`, `loop/backing_file`).

## Integration Role
- Installed by mkinitcpio udev Meson subdir into `.../initcpio/udev`.
- Acts as an event-time bridge between raw block-device discovery and LVM volume activation during initramfs boot.
- Prevents premature or redundant LVM scans by strict event and readiness checks, improving boot reliability/performance.

## Risks
- Hardcoded `/usr/bin/lvm` path assumes consistent binary location in initramfs/runtime.
- If blkid did not run first, valid PVs are skipped due to `ID_FS_TYPE` gate.
- Complex label/goto flow can be brittle for future edits; accidental rule-order changes may break activation timing.
- Persistent activation env flags (`LVM_*_PV_ACTIVATED`) must stay coherent across udev events or scans may be missed/repeated.

## Study Notes
- This is upstream LVM-oriented logic packaged into mkinitcpio’s udev rule set.
- The rule prioritizes safety: many early exits, then narrow paths to `lvm_scan`.
- Symlink creation (`lvm-pv-uuid-*`) is independent from eventual scan trigger and helps observability/debugging.
