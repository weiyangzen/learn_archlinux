# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/lvm.py

## Purpose
Thin LVM command utility layer: querying LV/VG/PV metadata and performing create/change/import/export/reduce operations.

## Important Symbols / Config
- `_lvm_info()` parses JSON output from `lvs/vgs/pvs` into model objects.
- `_lvm_info_with_retry()` retries up to 100 attempts with 3-second delay (~5 minutes max).
- Query functions: `lvm_vol_info()`, `lvm_group_info()`, `lvm_pvseg_info()`.
- Mutation functions: `lvm_pv_create()`, `lvm_vg_create()`, `lvm_vol_create()`, `lvm_vol_change()`, `lvm_vol_reduce()`, `lvm_export_vg()`, `lvm_import_vg()`.

## Dependencies
- Uses command wrappers `SysCommand`, `SysCommandWorker`.
- Synchronization via `udev_sync()` after PV/VG creation.
- Model types from `archinstall.lib.models.device` (volume/group/PV info classes, `Size` units).

## Integration Role
- Called by `filesystem.py` for LVM setup and post-creation introspection.
- Normalizes low-level command outputs into typed objects consumed by planner/executor logic.
- Adds resiliency against transient “no entry yet” states during volume creation.

## Risks
- Parser assumes report contains exactly one entry; multi-match filters or command output changes raise `ValueError`.
- `lvm_vol_create()` interacts through worker prompt injection (`'y\n'`), sensitive to command behavior changes.
- Retry window can add significant delay on repeated failures, impacting installation UX.

## Study Notes
- Explicit filtering of “File descriptor leaked” noise is practical and indicates known upstream tool quirks.
- `lvm_import_vg()` safely checks exported state first to avoid unnecessary failures.
- Size formatting consistently uses bytes for deterministic command arguments.
