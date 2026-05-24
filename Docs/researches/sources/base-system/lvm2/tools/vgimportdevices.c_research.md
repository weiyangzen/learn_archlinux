# Research: sources/base-system/lvm2/tools/vgimportdevices.c

Source group: `group-003879-7f279f533d5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/tools/vgchange.c`

- **Purpose**: Main implementation for `vgchange` and related subcommands: activation/deactivation, metadata property changes, lock lifecycle (`--lockstart/--lockstop`), lock type conversion, system ID changes, persistent reservation (PR) operations, and devices-file auto-import hooks.
- **Important symbols/config**:
  - `struct vgchange_params`: shared per-run state (`lock_start_count`, `lock_start_sanlock`, `vg_complete_to_activate`, `root_dm_uuid`).
  - Core flows: `vgchange_activate()`, `_activate_lvs_in_vg()`, `_vgchange_single()`, `vgchange()`.
  - Locking/cluster flows: `_vgchange_lock_start/_stop`, `_vgchange_locktype`, `vgchange_lock_start_stop_cmd()`, `vgchange_locktype_cmd()`.
  - PR/system-id flows: `_vgchange_system_id`, `_vgchange_systemid_single`, `_vgchange_persist_single`, `_vgchange_setpersist_single`.
  - Autoactivation optimization: `_vgchange_autoactivation_setup()` with online-PV scan shortcuts and `READ_WITHOUT_LOCK`/`PROCESS_SKIP_SCAN`.
  - Root-VG devices import trigger: `_get_rootvg_dev()` + `root_dm_uuid` checks, creates `DEVICES_IMPORT_PATH` marker.
- **Dependencies**:
  - Internal tools APIs (`process_each_vg`, `vg_write/vg_commit`, `lv_change_activate`, `lockd_*`, `persist_*`, label scan helpers, config tree accessors).
  - Device-id and devices-file helpers (`device_id_update_vg_uuid`, `devices_file_exists`).
  - DMEVENTD monitoring and background polling infrastructure.
- **Integration role**:
  - Central “VG state transition” orchestration layer; bridges CLI argument validation to lower-level metadata, locking daemon, PR, activation, and boot-time device import behavior.
  - Coordinates read modes (`READ_FOR_UPDATE`, `READ_FOR_ACTIVATE`, `READ_FOR_PERSIST`) and lock behavior flags in `cmd_context`.
- **Risks**:
  - High branch complexity around lockd + PR + foreign/shared VGs can cause subtle state mismatches.
  - Multiple “bypass” flags (`disable_pr_required`, lock disable flags, force modes) are recovery-friendly but risky if misused.
  - Autoactivation fast path relies on `/run/lvm` online markers; fallback logic is safe but path-specific behavior is easy to regress.
- **Study notes**:
  - Start from `vgchange()` argument matrix, then trace `_vgchange_single()` dispatch.
  - Separately map activation path vs locktype/systemid/persist command-specific entrypoints.
  - Pay attention to comments documenting staged sanlock conversion and rootvg device-import boot flow.

---

## `sources/base-system/lvm2/tools/vgck.c`

- **Purpose**: Implements `vgck` validation and optional metadata update/repair-ish writeback (`--updatemetadata`).
- **Important symbols/config**:
  - `vgck_single()`: runs `vg_validate()` and fails on missing PVs.
  - `_update_metadata_single()`: `vg_write` + `vg_commit` plus special bad-MDA rewrite path (`vg_write_commit_bad_mdas`), with `preserve_text_fidtc/free_text_fidtc`.
  - `_update_metadata()`: sets tolerant flags (`handles_missing_pvs`, `wipe_outdated_pvs`, `handles_unknown_segments`).
- **Dependencies**:
  - Metadata text format helpers (`lib/format_text/format-text.h`) and VG processing pipeline.
- **Integration role**:
  - Health-check command and controlled metadata refresh path used to normalize or recover metadata state where possible.
- **Risks**:
  - Not full corruption repair (explicit TODO: label/pv header and some MDA header corruption not fixable).
  - Update path writes metadata; operationally sensitive despite “cleanup” intent.
- **Study notes**:
  - Compare plain `vgck` and `vgck --updatemetadata` behavior; they are materially different (read/validate vs write/commit path).

---

## `sources/base-system/lvm2/tools/vgcreate.c`

- **Purpose**: Creates a new VG from provided PV devices, including optional lock type and PR setup.
- **Important symbols/config**:
  - Parses and validates `pvcreate_params` and `vgcreate_params`.
  - Name collision prevention via explicit VG lock + label scan before PV creation.
  - Sets initial VG properties (`extent_size`, `max_lv`, `max_pv`, alloc policy, `system_id`, metadata copies, persist flags, `NOAUTOACTIVATE`).
  - `lockd_init_vg()` performs second metadata write for lock-type/lock-args initialization.
- **Dependencies**:
  - Global/lockd locks, lvmcache label scan, PV creation helpers, PR helpers (`persist_vgcreate_update`), lockd start/wait.
- **Integration role**:
  - Entry point for new VG lifecycle; integrates PV initialization, metadata creation, optional shared-locking bootstrap.
- **Risks**:
  - Multi-step creation (initial write then lockd init) has partial-failure paths that must clean up correctly.
  - Shared VG path combines PR and lockspace startup; interruption can leave partially initialized runtime state.
- **Study notes**:
  - Follow lock order and rollback labels (`goto_bad`) carefully; this file is a good reference for safe VG creation sequencing.

---

## `sources/base-system/lvm2/tools/vgdisplay.c`

- **Purpose**: Implements `vgdisplay` output modes (colon, short/full, columns passthrough).
- **Important symbols/config**:
  - `_vgdisplay_colon_single()`, `_vgdisplay_general_single()`.
  - `-A` (`activevolumegroups_ARG`) filtering.
  - `--verbose` adds LV and PV detail via `process_each_lv_in_vg`/`process_each_pv_in_vg`.
  - `vgdisplay_columns_cmd()` delegates to `vgs()`.
- **Dependencies**:
  - Display-format helpers (`vgdisplay_colons`, `vgdisplay_short`, `vgdisplay_full`, `lvdisplay_full`, `pvdisplay_short`).
- **Integration role**:
  - Read/report command layer over existing VG iteration infrastructure.
- **Risks**:
  - Minimal logic risk; mostly argument-mode gating.
- **Study notes**:
  - Distinguish command variants (`vgdisplay_colon_cmd`, `vgdisplay_general_cmd`, columns alias) from placeholder `vgdisplay()` stub.

---

## `sources/base-system/lvm2/tools/vgexport.c`

- **Purpose**: Marks VGs/PVs as exported and clears ownership (`system_id`), with optional PR stop.
- **Important symbols/config**:
  - `vgexport_single()`: requires inactive LVs; for shared VGs, checks lockable inactive state across hosts via `lockd_lv`.
  - Sets `EXPORTED_VG` on VG and all PVs; `vg->system_id = NULL`.
- **Dependencies**:
  - VG write/commit pipeline, lockd LV lock checks, PR helper (`persist_stop`).
- **Integration role**:
  - Ownership transfer preparation for migration/import workflows.
- **Risks**:
  - Shared VG checks depend on distributed lock state; failure handling must prevent partial metadata flips.
- **Study notes**:
  - Observe strict CLI gating for `-a`/`--select`/args combinations before processing.

---

## `sources/base-system/lvm2/tools/vgextend.c`

- **Purpose**: Extends VG with new PVs or restores missing PV flags (`--restoremissing`).
- **Important symbols/config**:
  - `struct vgextend_params` holds `pvcreate_params`.
  - `_vgextend_single()`: adds PVs, optionally adjusts metadata copy preference on `--metadataignore`, starts PR on added devs when required.
  - `_vgextend_restoremissing()` + `_restore_pv()` clears `MISSING_PV` flags for recovered devices.
- **Dependencies**:
  - PV prep (`pvcreate_each_device`), label scan/cache, VG write/commit, PR extension helper (`persist_start_extend`).
- **Integration role**:
  - Capacity expansion and certain recovery operations while tolerating missing PV context.
- **Risks**:
  - Metadata copy auto-adjust behavior can surprise operators when `metadataignore` changes effective policy.
  - Restoremissing only fixes flags; correctness depends on actual PV presence and identity.
- **Study notes**:
  - Note `PROCESS_SKIP_SCAN` usage with specific VG name after pre-scan; this pattern appears in other tools too.

---

## `sources/base-system/lvm2/tools/vgimport.c`

- **Purpose**: Reverses export state: imports VG, clears `EXPORTED_VG` flags, may set local `system_id`, and optionally starts PR before write.
- **Important symbols/config**:
  - `_vgimport_single()`: rejects non-exported and partial VGs (unless force path sets missing-PV handling at command level).
  - Calls `persist_start_include()` before commit.
  - Invalidates hints post-import.
- **Dependencies**:
  - Hint subsystem, PR subsystem, VG write/commit.
- **Integration role**:
  - Complements `vgexport`; key step in disk migration/reattachment workflows.
- **Risks**:
  - Force-import of missing-PV VGs can enable repair workflows but may import incomplete state.
- **Study notes**:
  - Command definition constrains `--persist` to `start`; code relies on that for safe `disable_pr_required` bypass.

---

## `sources/base-system/lvm2/tools/vgimportclone.c`

- **Purpose**: Imports cloned VG devices by re-identifying VG/PVs (new UUIDs), assigning a non-conflicting VG name, and optionally importing into devices file.
- **Important symbols/config**:
  - `struct vgimportclone_params`: device list and naming/import options.
  - `_update_vg()`: validates device set matches VG exactly, regenerates VG/PV IDs, rewrites LV LVID prefixes, clears shared/PR settings.
  - Name conflict resolution by scanning “other devices” and generating suffix (`base`, `base1`, `base2`, ...).
- **Dependencies**:
  - `lvmcache`, label scanning APIs, device-id APIs (`device_id_add`, `device_ids_write`), manual lock ordering on old/new names.
- **Integration role**:
  - Safe clone onboarding path preventing UUID/name collisions with existing storage.
- **Risks**:
  - Multi-phase scan/invalidate/rescan workflow is complex; ordering bugs could reintroduce duplicate-cache confusion.
  - Requires complete device set; partial argument lists hard-fail.
- **Study notes**:
  - Track filter mode toggles (`filter_nodata_only`, `filter_deviceid_skip`) carefully; they are central to correctness.

---

## `sources/base-system/lvm2/tools/vgimportdevices.c`

- **Purpose**: Imports PV device IDs from VGs into `system.devices` (or configured devices file), optionally root-VG auto mode.
- **Important symbols/config**:
  - `struct vgimportdevices_params`: counts added devices and root-VG targeting state.
  - `_vgimportdevices_single()`: adds device IDs for PVs; may skip metadata update for foreign/shared VGs.
  - Root auto mode helpers: `_get_rootvg_dev()` and `_clear_rootvg_auto()` (`auto-import-rootvg` + `/run/lvm/lvm-devices-import`).
- **Dependencies**:
  - Device file lifecycle (`setup_devices_file`, lock/touch/write), device-id add/write APIs, root device UUID discovery.
- **Integration role**:
  - Bootstrapping/maintaining device allowlist file from current VG topology, including first-boot root VG auto-import workflow.
- **Risks**:
  - File-creation and rollback logic (`created_file` unlink on failure) is sensitive; partial failures can affect host device policy.
  - Imports all-system scan scope intentionally bypasses deviceid filter; misconfiguration can broaden visibility.
- **Study notes**:
  - Understand filter inversion in this command (`skip deviceid`, use regex filter) vs normal LVM behavior.

---

## `sources/base-system/lvm2/tools/vgmerge.c`

- **Purpose**: Merges one or more source VGs into a destination VG.
- **Important symbols/config**:
  - `_vgmerge_single()` handles two-VG merge transaction.
  - Compatibility checks: inactive source LVs, `vgs_are_compatible`, PR setting equality, non-shared requirement.
  - Resolves LVID collisions by regenerating secondary ID component.
  - Moves PVs/LVs/metadata areas, updates counts, manages pool metadata spare.
- **Dependencies**:
  - VG read/update locking, archive/backup, LV removal helpers, metadata spare handlers.
- **Integration role**:
  - Structural metadata transform combining VGs while preserving LV identity uniqueness.
- **Risks**:
  - Large in-memory graph mutation; ordering/rollback mistakes can corrupt relation consistency.
  - Shared VGs explicitly unsupported.
- **Study notes**:
  - Lock ordering by VG name lexical order is used to avoid deadlocks.

---

## `sources/base-system/lvm2/tools/vgmknodes.c`

- **Purpose**: Recreates/refreshes device nodes for LVs; optional LV refresh.
- **Important symbols/config**:
  - `_vgmknodes_single()`: optional `lv_refresh` when `--refresh`, then `lv_mknodes`.
  - In non-udev-sync environments, performs global `lv_mknodes(cmd, NULL)` first.
- **Dependencies**:
  - Udev sync capability check, LV iteration (`process_each_lv`).
- **Integration role**:
  - Node management utility for device mapper visibility consistency.
- **Risks**:
  - Low logical complexity; mostly environment-dependent behavior.
- **Study notes**:
  - Behavior differs significantly depending on `dm_udev_get_sync_support()`.

---

## `sources/base-system/lvm2/tools/vgreduce.c`

- **Purpose**: Removes PVs from VG or repairs VG by removing missing PV/LV artifacts (`--removemissing`).
- **Important symbols/config**:
  - `struct vgreduce_params`: tracks `force/fixed/already_consistent`.
  - `_remove_pv()`: refuses last PV removal and PVs still hosting extents.
  - Repair path: `_consolidate_vg()` (remove empty missing PVs), `_make_vg_consistent()` (handles partial RAID/mirror/LV removal and dependency restarts).
- **Dependencies**:
  - PV/LV graph helpers, RAID/mirror repair helpers, `process_each_pv`/`process_each_vg`.
- **Integration role**:
  - Critical recovery/maintenance command for degraded VGs.
- **Risks**:
  - Force repair can remove partial LVs and dependencies; data-loss potential if used incorrectly.
  - Restart loop logic in `_make_vg_consistent()` is necessary but complex.
- **Study notes**:
  - Distinguish normal PV removal path from repair mode; argument validation tightly enforces this split.

---

## `sources/base-system/lvm2/tools/vgremove.c`

- **Purpose**: Removes entire VG, including contained LVs, metadata spare LV, PV metadata, lockd/PR cleanup.
- **Important symbols/config**:
  - `_vgremove_single()` translates force/yes semantics, prompts as needed, removes visible LVs via `process_each_lv_in_vg`.
  - Performs lockd pre/post free hooks and PR finish hooks (`persist_finish_before/after`).
  - Calls `online_vgremove()`, `vg_remove_pvs()`, `vg_remove()`.
- **Dependencies**:
  - LV removal path, lockd subsystem, online device tracking, PR subsystem.
- **Integration role**:
  - Final destructive lifecycle endpoint for a VG.
- **Risks**:
  - Highly destructive; relies on coordinated cleanup ordering to avoid stale locks/PR state.
- **Study notes**:
  - Internal comment about disabling per-LV selection is important for correct `--select` semantics at VG granularity.

---

## `sources/base-system/lvm2/tools/vgrename.c`

- **Purpose**: Renames VG safely with lock ordering, lockd integration, metadata update, and `/dev` path refresh implications.
- **Important symbols/config**:
  - `struct vgrename_params`: old/new names, UUID-old-name handling, lock order flags.
  - Handles case where old identifier is UUID and resolved later by `process_each_vg`.
  - `_vgrename_single()` checks name collisions and UUID-string collision with existing VG IDs.
  - PR key file rename hook and lockd rename before/final hooks.
- **Dependencies**:
  - Lvmcache name/UUID lookups, VG write/commit, lockd rename hooks, backup removal.
- **Integration role**:
  - Identity-change operation coordinating metadata, runtime lock context, and device namespace effects.
- **Risks**:
  - Lock sequencing is non-trivial; explicit pre-lock/deferred-lock logic exists to avoid deadlock/order violations.
- **Study notes**:
  - Read together with lock-order comments; this file is a good template for two-name operations.

---

## `sources/base-system/lvm2/tools/vgscan.c`

- **Purpose**: Scans and reports VGs; optional DBus notify mode and optional node creation.
- **Important symbols/config**:
  - `_vgscan_single()` prints found VG metadata format and exported status.
  - `--notifydbus` path validates build/config support and emits PV/VG/LV notifications.
  - `--cache` is deprecated/no-op warning (lvmetad removed).
  - Optional `--mknodes` delegates to `vgmknodes`.
- **Dependencies**:
  - VG iteration, backup check, notification support checks.
- **Integration role**:
  - Discovery/reporting utility and legacy compatibility surface.
- **Risks**:
  - Low; primary risk is operator misunderstanding of deprecated `--cache`.
- **Study notes**:
  - Return code merges scan and optional mknodes result by max severity.

---

## `sources/base-system/lvm2/tools/vgsplit.c`

- **Purpose**: Splits PVs/LVs from one VG into another (existing or new), preserving LV dependency integrity across many segment types.
- **Important symbols/config**:
  - Core movers: `_move_lvs`, `_move_snapshots`, `_move_mirrors`, `_move_raids`, `_move_thins`, `_move_vdos`, `_move_cache`, plus recursive `_lv_tree_move`.
  - Validates non-shared VGs only; supports either PV-list split or `-n <LV>`-driven split.
  - New VG setup via `vgcreate_params` if destination does not exist.
  - Two-phase safety write for new VG: write destination as `EXPORTED_VG`, then update source, then clear export on destination.
  - PR transition logic for moved devices (`persist_start`, `persist_stop_devs`) based on source/destination PR modes.
- **Dependencies**:
  - VG/PV/LV mutation helpers, metadata area split (`vg_split_mdas`), pool metadata spare handling, archive/backup, PR helpers.
- **Integration role**:
  - Complex topology transformation command used for reorganizing storage layouts.
- **Risks**:
  - Highest complexity among these files: many LV-type-specific invariants to avoid cross-VG dependency splits.
  - Crash-consistency handled by staged writes, but recovery may still require manual follow-up (noted in comments).
- **Study notes**:
  - Study in order: PV movement, LV-type dependency movers, MDA split, staged commit strategy.
  - Cache/thin/raid handling has nuanced “all components move together” constraints that are easy regression points.

