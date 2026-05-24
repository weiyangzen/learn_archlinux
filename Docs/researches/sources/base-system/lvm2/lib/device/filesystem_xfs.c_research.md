# Research: sources/base-system/lvm2/lib/device/filesystem_xfs.c

Source group: `group-003804-592b78cc0439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/device/device_id.c`

- **Purpose**: Core implementation of LVM’s `system.devices` model: read persisted device identities, match them to runtime devices, validate against on-disk PV metadata, search for renamed/moved PVs, and rewrite/backup the file safely.
- **Important symbols/config**:
  - File/version constants: `DEVICES_FILE_MAJOR/MINOR`, `_devices_file_version`.
  - Refresh logic: `_new_refresh_timestamp`, `REFRESH_UNTIL`, `devices_device_ids_refresh_CFG`.
  - Matching/identity APIs: `device_id_system_read`, `device_id_system_read_preferred`, `_match_du_to_dev`, `device_ids_match`.
  - Reconciliation/update: `device_ids_validate`, `device_ids_search`, `device_ids_check_serial`, `device_ids_write`.
  - Locking/version race checks: `_lock_devices_file`, `device_ids_version_unchanged`, `_device_ids_update_try`.
  - Temporary optimization marker: `_searched_file` (`/run/searched_devnames*`) to suppress repeated failed rename searches.
- **Dependencies**: dev-cache/dev-iter, filter chain, label/lvmcache metadata, sysfs readers, CRC/hash, dm uuid helpers, nvme/vpd id readers, command config tree.
- **Integration role**: Central bridge between static trust policy (`system.devices`) and dynamic discovery (`dev_cache_scan` + label scan). Determines which devices pass device-id filtering and keeps persisted mapping healthy over time.
- **Risks**:
  - Concurrency/race complexity around shared/exclusive locking and optimistic “write only if version unchanged”.
  - Identity ambiguity (`sys_serial`, duplicate PVIDs, changing wwids) can cause transient mismatches and corrective rewrites.
  - Behavior depends on sysfs content stability and ordering assumptions for hash optimization.
  - Many state flags on `cmd`/`dev` make control flow subtle; regressions can hide devices or over-include stale ones.
- **Study notes**:
  - Read in lifecycle order: `device_ids_read` -> `device_ids_match` -> label scan -> `device_ids_validate` -> optional `device_ids_search/check_serial` -> `device_ids_write`.
  - Track the relationship between `struct dev_use` (`cmd->use_devices`) and `struct dev_id` (`dev->ids`, `dev->id`), and flags like `DEV_MATCHED_USE_ID`, `DEV_UPDATE_USE_ID`.

## FILE: `sources/base-system/lvm2/lib/device/device_id.h`

- **Purpose**: Public interface for device-id persistence/matching/validation and `system.devices` locking utilities.
- **Important symbols**:
  - Lifecycle: `device_ids_read/write/match/validate/search`.
  - Mutation helpers: `device_id_add`, `device_id_pvremove`, `device_id_lvremove`, `device_id_update_vg_uuid`.
  - Lookup helpers: `get_du_for_*`, `device_id_system_find/list/read`.
  - Lock/file helpers: `lock_devices_file*`, `unlock_devices_file`, `devices_file_exists/touch/version`.
  - ID typing/mapping: `idtype_to_str`, `idtype_from_str`, SCSI/NVMe type conversion helpers.
- **Dependencies**: `toolcontext.h`, `device.h`; consumers include command paths that maintain or query `system.devices`.
- **Integration role**: Boundary used by higher-level command flows (pv/vg/lvmdevices/pvscan paths).
- **Risks/study notes**: API has many side-effecting calls via `cmd_context`; callers must understand locking and update sequencing to avoid stale writes.

## FILE: `sources/base-system/lvm2/lib/device/filesystem.c`

- **Purpose**: Filesystem-awareness layer for LV resize workflows, including mounted-state detection, dm-crypt stacking, and dispatch to external helper for fs/crypt resize steps.
- **Important symbols/config**:
  - Helper path resolution: `LVRESIZE_FS_HELPER_PATH` env, `global_lvresize_fs_helper_executable_CFG`.
  - Discovery: `fs_get_info`, `_fs_get_mnt`, `_btrfs_get_mnt`, `lv_crypt_is_active`.
  - Safety check: `fs_mount_state_is_misnamed` (detects mount/device-name inconsistency after LV rename).
  - Execution: `fs_reduce_script`, `fs_extend_script`, `crypt_resize_script`.
- **Dependencies**: blkid-based fs probing (`fs_get_blkid`), dm/sysfs helpers, `/etc/mtab` + `/proc/mounts`, `exec_cmd`, crypt table offset query.
- **Integration role**: Used by resize commands to decide whether/where/how to run filesystem and crypt resize operations.
- **Risks**:
  - Heavy reliance on runtime mount metadata consistency; rename edge cases intentionally fail-safe.
  - External helper script is a hard operational dependency.
  - btrfs multi-device mount resolution is complex and sysfs-dependent.
- **Study notes**: Follow `fs_info` population path carefully, especially when `fstype=crypto_LUKS` and `needs_crypt` alters the effective device path.

## FILE: `sources/base-system/lvm2/lib/device/filesystem.h`

- **Purpose**: Defines filesystem-resize contract and shared state struct.
- **Important symbols**:
  - `struct fs_info` encapsulates filesystem type, mountpoint, sizing fields, crypt-layer offsets/device, and action flags (`needs_*`).
  - Public APIs: `fs_get_info`, `fs_extend_script`, `fs_reduce_script`, `crypt_resize_script`, `fs_mount_state_is_misnamed`, `lv_crypt_is_active`, `fs_xfs_update_size_mounted`.
- **Integration role**: Shared interface between LV resize orchestration and fs-specific helpers.
- **Risks/study notes**: Bitfield flags drive behavior; incorrect flag combinations can produce wrong helper command sequences.

## FILE: `sources/base-system/lvm2/lib/device/filesystem_xfs.c`

- **Purpose**: Correct mounted XFS size reporting by querying kernel geometry (`XFS_IOC_FSGEOMETRY`) instead of trusting blkid’s `FSLASTBLOCK`.
- **Important symbols**: `fs_xfs_update_size_mounted`, fallback local `xfs_fsop_geom` when XFS headers are unavailable.
- **Dependencies**: XFS ioctl interface and mount directory access.
- **Integration role**: Called from `fs_get_info` for mounted XFS volumes.
- **Risks**:
  - ioctl portability/header availability differences handled via compile-time fallback, but kernel ABI assumptions remain.
  - Fails if mount dir isn’t accessible or ioctl unsupported.

## FILE: `sources/base-system/lvm2/lib/device/nvme.c`

- **Purpose**: NVMe-specific device identity and persistent reservation support.
- **Important symbols**:
  - WWID ingestion: `dev_read_nvme_wwids` (UUID/NGUID/EUI64 via libnvme identify paths).
  - PR inspection: `dev_read_reservation_nvme`, `dev_find_key_nvme`.
  - Compile-time gates: `#ifdef NVME_SUPPORT`; stubs return no data when unavailable.
- **Dependencies**: `libnvme`, device path I/O, endian conversion, LVM device-id types.
- **Integration role**:
  - Supplies NVMe IDs used by `device_id.c` matching/fallback logic.
  - Supports clustered reservation/key workflows via PR report parsing.
- **Risks**:
  - Fixed report buffer (`NVME_PR_BUF_SIZE`) bounds max processed entries; code clamps but may miss excess keys.
  - Behavior differs significantly when built without NVMe support (silent functional reduction).
- **Study notes**: Track the dual identity path: sysfs wwid vs libnvme historical IDs, which is important for renamed/quirked devices.

## FILE: `sources/base-system/lvm2/lib/device/online.c`

- **Purpose**: Manages ephemeral `/run` online-state files for PV/VG discovery and pvscan-driven autoactivation coordination.
- **Important symbols**:
  - Parse/create state: `online_pvid_file_read`, `online_pvid_file_create`, `online_vg_file_create/remove`.
  - Query lists: `get_pvs_online`, `get_pvs_lookup`, `online_pvid_file_exists`.
  - Housekeeping: `online_dir_setup`, `online_lookup_file_remove`, `online_vgremove`.
- **Dependencies**: runtime directories (`PVS_ONLINE_DIR`, `VGS_ONLINE_DIR`, `PVS_LOOKUP_DIR`), name validation, simple filesystem I/O.
- **Integration role**: Lightweight registry of currently-seen PVs/VGs between pvscan and activation logic.
- **Risks**:
  - Ephemeral/non-synced writes are intentional; crash/reboot clears state.
  - Duplicate PVID detection is best-effort and logs errors, but race windows still exist with concurrent scans.
- **Study notes**: File format is intentionally minimal (`major:minor`, optional `vg:`, `dev:`); parsing is defensive and tolerant of partial fields.

## FILE: `sources/base-system/lvm2/lib/device/online.h`

- **Purpose**: Public API/types for online PV/VG file management.
- **Important symbols**:
  - `struct pv_online` list node carrying PVID/devno/vgname/devname.
  - Logging macros `log_print_pvscan` / `log_error_pvscan` that conditionally prepend `pvscan[pid]`.
  - Function declarations for create/read/remove/list operations.
- **Integration role**: Used by pvscan/autoactivation-related code paths.
- **Risks/study notes**: Macro logging behavior depends on `cmd->udevoutput`; important for journal readability and avoiding duplicate prefixes.

## FILE: `sources/base-system/lvm2/lib/device/parse_vpd.c`

- **Purpose**: Normalizes and parses SCSI VPD identifiers/serials into LVM-friendly canonical forms.
- **Important symbols**:
  - Normalizers: `format_general_id`, `format_t10_id`.
  - Parsers: `parse_vpd_ids` (VPD page 0x83 IDs), `parse_vpd_serial` (VPD page 0x80 serial).
  - Helper: `_to_hex` for binary-to-hex textual IDs.
- **Dependencies**: `dev_add_scsi_wwid` from device-id layer; C type/ctype/string utilities.
- **Integration role**: Feeds `dev->wwids` population consumed by `device_id.c` matching logic.
- **Risks**:
  - Binary descriptor parsing is boundary-sensitive; code clamps lengths but malformed data can still reduce fidelity.
  - Normalization rules (space/quote filtering, underscore insertion) can collapse distinctions across odd vendor strings.
- **Study notes**: Pay attention to SCSI descriptor type mapping (`t10`, `eui`, `naa`, type 8 name string) and how that maps to LVM idtype selection.

