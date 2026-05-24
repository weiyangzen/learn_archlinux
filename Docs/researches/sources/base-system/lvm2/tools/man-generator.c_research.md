# Research: sources/base-system/lvm2/tools/man-generator.c

Source group: `group-003876-579193b2a5af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/tools/man-generator.c`

- **Purpose**
  - Standalone generator for LVM man pages and indexes (`lvm-index(7)`, `lvm-categories(7)`, `lvm-args(7)`), driven by command/option metadata compiled from `command.h`/`command.c`.
- **Important symbols/config**
  - CLI modes in `main`: `--primary`, `--secondary`, `--check`, `--index`, `--categories`, `--args`, `--with-condition-markers`.
  - Rendering core: `_print_man_usage`, `_print_man_all_options_*`, `_print_man_option_desc`, `_print_val_man`.
  - Index pipeline: `_get_index_cname`, `_print_alphabetical_index`, `_print_category_index`; categories from `_cmd_categories`.
  - Validation logic: `_check_overlap`, `_compare_cmds`, `_compare_opt_lists` detects ambiguous/repeated command forms.
- **Dependencies**
  - Heavy dependency on generated/static command tables (`commands`, `command_names`, `opt_names`, `val_names`, etc.) from included `command.c`.
  - Uses libc I/O/filesystem (`open/fstat/read/access/fopen/qsort`).
- **Integration role**
  - Build-time/docs-time tooling: converts internal command model into troff macros/manpage text and consistency checks.
- **Risks**
  - String-format duplication vs `vals.h` noted by FIXME (`_print_val_man`) can drift.
  - Static buffers and ad-hoc parsing (`_man_long_opt_name`, meta file parsing) are sensitive to future field size/format changes.
  - Complexity of conditional/variant rendering can produce subtle docs mismatches without failing build.
- **Study notes**
  - Start with `main` mode gating, then follow `_print_man` flow.
  - For index behavior, trace `_get_index_cname` fallback order: `_des` -> `_main` -> builtin metadata table.

---

### `sources/base-system/lvm2/tools/polldaemon.c`

- **Purpose**
  - Generic polling engine for long-running LV operations (notably pvmove/lvconvert), with both classic polling and optional `lvmpolld` backend.
- **Important symbols/config**
  - Progress API: `poll_mirror_progress`, `_check_lv_status`.
  - Single-task loop: `wait_for_single_lv` (captures UUID to avoid name-reuse races).
  - Multi-VG polling: `_poll_vg`, `_poll_for_all_vgs`.
  - `lvmpolld` path (guarded by `LVMPOLLD_SUPPORT`): `_lvmpoll_daemon*`, `_lvmpolld_poll_for_all_vgs`.
  - Orchestration entry: `poll_daemon`; parameter init in `_daemon_parms_init` (`--interval`, `--abort`, plus-sign semantics for wait-before-testing).
- **Dependencies**
  - LVM metadata/locking APIs (`vg_read`, `lockd_vg`, `find_lv`, `lvmcache_*`, `process_each_vg`).
  - External daemon client `lib/lvmpolld/lvmpolld-client.h`.
- **Integration role**
  - Shared operational backend used by command-specific pollers through `struct poll_functions` callbacks.
- **Risks**
  - Locking and VG reread paths are complex; error handling must avoid stale locks.
  - Different behavior between classic and lvmpolld modes can diverge over time.
  - Background daemonization path intentionally exits child; regressions here can cause duplicate execution.
- **Study notes**
  - Understand callback contract in `daemon_parms.poll_fns` first; command-specific files supply semantics.

---

### `sources/base-system/lvm2/tools/pvchange.c`

- **Purpose**
  - Implements `pvchange` mutations: allocatable flag, tags, metadata ignore, UUID change.
- **Important symbols/config**
  - Worker: `_pvchange_single`; command entry: `pvchange`.
  - Validates duplicate PV device conditions; special handling for orphan vs in-VG PVs.
  - UUID path updates devices file (`get_du_for_pvid`, `device_ids_write`) and forces global lock ordering behavior in caller.
- **Dependencies**
  - PV/VG metadata write pipeline (`pv_write`, `vg_write`, `vg_commit`, `backup`).
  - Tag subsystem (`change_tag`), duplicate detection/cache helpers.
- **Integration role**
  - One of core PV mutators; executed via `process_each_pv` with per-PV accounting.
- **Risks**
  - UUID changes are high-impact: requires active-LV checks, duplicate-PV safeguards, device-id file synchronization.
  - Different lock paths for orphan PVs (`lock_global_convert`) vs VG-owned PVs can be subtle.
- **Study notes**
  - Focus on precondition matrix: orphan/non-orphan, `--uuid`, tags, metadataignore, force levels.

---

### `sources/base-system/lvm2/tools/pvck.c`

- **Purpose**
  - Deep PV metadata inspection/forensics and repair utility (`--dump`, `--repairtype`, `--repair`), including raw metadata extraction and header rebuilding.
- **Important symbols/config**
  - Main dispatcher: `_pvck_mf`.
  - Parsing/settings: `struct settings`, `_get_settings`.
  - Dump flows: `_dump_headers`, `_dump_metadata`, `_dump_search`, `_dump_found`, `_dump_backup_to_raw`.
  - Repair flows: `_repair_label_header`, `_repair_pv_header`, `_repair_metadata`, `_update_mda`.
  - Raw structure validators: `_check_label_header`, `_check_pv_header`, `_check_mda_header`, `_dump_raw_locn`, `_dump_current_text`.
- **Dependencies**
  - On-disk format structs (`label_header`, `pv_header`, `mda_header`, `raw_locn`) and config parser (`dm_config_*`).
  - Device I/O via both real block device and regular file abstraction (`devicefile` + `_read_bytes`).
- **Integration role**
  - Recovery/diagnostic path when normal metadata flows fail; bridges backup text metadata and raw on-disk structures.
- **Risks**
  - Very high data-corruption risk if incorrect settings or wrong device are used; code includes many prompts/warnings but still writes raw sectors.
  - Heuristic search/reconstruction logic (e.g., metadata boundary scans) can produce ambiguous results.
  - Mixed byte/sector arithmetic is error-prone; code carefully annotates units but requires close review.
- **Study notes**
  - Track units rigorously (`bytes` vs `sectors` comments are critical).
  - Read `_repair_pv_header` end-to-end; it embodies most recovery policy decisions.

---

### `sources/base-system/lvm2/tools/pvcreate.c`

- **Purpose**
  - Implements `pvcreate`, including normal initialization and recovery-oriented restore mode (`--restorefile`, `--uuid`).
- **Important symbols/config**
  - Recovery arg validation: `_pvcreate_restore_params_from_args`.
  - Recovery value import from backup VG: `_pvcreate_restore_params_from_backup`.
  - Main flow in `pvcreate`: defaults -> recovery args -> backup-derived params -> standard args -> per-device create.
- **Dependencies**
  - Backup parser (`backup_read_vg`, `find_pv_in_vg_by_uuid`), PV creation toollib (`pvcreate_each_device`).
  - Global locking/hints invalidation (`lock_global("ex")`, `clear_hint_file`).
- **Integration role**
  - Primary PV provisioning command sharing lower-level creation path with `pvremove`.
- **Risks**
  - Restore mode parameter consistency is critical; wrong UUID/size/layout can break VG recoverability.
  - Locking is mandatory because orphan set changes.
- **Study notes**
  - Compare with `pvremove.c` to understand shared toollib path and differing flags.

---

### `sources/base-system/lvm2/tools/pvdisplay.c`

- **Purpose**
  - Implements `pvdisplay` reporting variants (traditional output and columns mode).
- **Important symbols/config**
  - Per-PV formatter: `_pvdisplay_single` handles `--short`, `--colon`, `--maps`.
  - Entrypoints: `pvdisplay_cmd`, `pvdisplay_columns_cmd`; placeholder `pvdisplay` emits internal-error if wrong command binding is used.
- **Dependencies**
  - Reporting helpers (`pvdisplay_full`, `pvdisplay_colons`, `pvdisplay_segments`, `pvs`).
- **Integration role**
  - Read-only inspection command; columns mode routes into shared report engine.
- **Risks**
  - Mostly low-risk; main caveat is command-definition wiring to correct entrypoint.
- **Study notes**
  - Distinguish free-space computation for orphan PVs vs VG member PVs.

---

### `sources/base-system/lvm2/tools/pvmove.c`

- **Purpose**
  - Implements `pvmove`: setup of temporary mirror-based relocation and handoff to polling/finishing logic.
- **Important symbols/config**
  - Setup paths: `_pvmove_setup_single` (new/in-progress detection), `_set_up_pvmove_lv`, `_insert_pvmove_mirrors`.
  - Allocation filtering: `_get_allocatable_pvs`, `_trim_allocatable_pvs`, `_remove_sibling_pvs_from_trim_list` (RAID sibling collocation logic).
  - Poll integration: `pvmove_poll` uses shared `poll_daemon` with `_pvmove_fns`.
  - Entry command: `pvmove` handles arg parsing, lvmlockd/lvmpolld constraints, abort/read modes.
- **Dependencies**
  - Mirror/segment manipulation APIs (`lv_add_mirrors`, `insert_layer_for_segments_on_pv`, `split_parent_segments_for_layer`).
  - Poll backend (`polldaemon.c`) and finish/update callbacks (`pvmove_poll.c`).
- **Integration role**
  - Core data-migration workflow spanning metadata transforms, activation state management, and asynchronous progress.
- **Risks**
  - Complex activation/locking semantics (shared VGs, exclusive activation, abort path).
  - Allocation trimming for RAID/mirror can over-constrain and fail moves in tight-space scenarios.
  - Mid-operation state continuity depends on robust ID capture (`vg/lv/lvid`) and poll handoff.
- **Study notes**
  - Follow two-pass logic in `_set_up_pvmove_lv`: first trim destination PVs, then build mirror layers from bottom-level LVs.

---

### `sources/base-system/lvm2/tools/pvmove_poll.c`

- **Purpose**
  - Command-specific poll callbacks for pvmove: segment progression and final cleanup/commit.
- **Important symbols/config**
  - Mirror leg selection/removal: `_is_pvmove_image_removable`, `_detach_pvmove_mirror` (abort changes removed leg).
  - Progression callback: `pvmove_update_metadata`.
  - Completion callback: `pvmove_finish` (detach mirror, refresh affected LVs, deactivate components, remove temp LV, write VG).
- **Dependencies**
  - Called by generic poll daemon through `struct poll_functions`.
  - Uses activation/status APIs (`activate_pvmoved_lvs`, `lv_info`, `deactivate_lv`, `vg_write/vg_commit`).
- **Integration role**
  - Final state reconciler that converts temporary pvmove infrastructure back into stable LV/VG metadata.
- **Risks**
  - Cleanup ordering is sensitive; failure can leave orphan temp/component LVs.
  - Uses visible-LV count sanity check to detect incomplete cleanup.
- **Study notes**
  - Review abort behavior differences carefully (`--abort` affects which mirror image is removed).

---

### `sources/base-system/lvm2/tools/pvmove_poll.h`

- **Purpose**
  - Header exposing pvmove poll callback API.
- **Important symbols/config**
  - Declares `pvmove_update_metadata` and `pvmove_finish`.
- **Dependencies**
  - Shared by `pvmove.c` and `pvmove_poll.c`.
- **Integration role**
  - Thin contract layer for command-specific behavior injected into generic polling framework.
- **Risks**
  - Minimal; interface drift risk if callback signatures change.
- **Study notes**
  - Keep synchronized with `struct poll_functions` expectations in `polldaemon` path.

---

### `sources/base-system/lvm2/tools/pvremove.c`

- **Purpose**
  - Implements `pvremove`, reusing pvcreate toollib path with remove semantics.
- **Important symbols/config**
  - Sets `pvcreate_params` flags: `is_remove`, force/yes, target PV list.
  - Lock behavior: attempts global ex lock; allows `-ff` path to proceed without it.
  - Disables VG lockd in force-clear mode (`cmd->lockd_vg_disable = 1`).
- **Dependencies**
  - Shared backend `pvcreate_each_device`; cache scan helpers.
- **Integration role**
  - PV de-initialization command in orphan-PV management lifecycle.
- **Risks**
  - Force mode intentionally bypasses some locking safeguards; potential concurrency hazards.
- **Study notes**
  - Compare lock policy with `pvcreate` for rationale behind stricter vs forced behavior.

---

### `sources/base-system/lvm2/tools/pvresize.c`

- **Purpose**
  - Implements `pvresize` across one or more PVs, updating usable size metadata.
- **Important symbols/config**
  - Worker: `_pvresize_single`; command entry: `pvresize`.
  - Validates non-negative `--setphysicalvolumesize`.
  - Converts global lock from shared to exclusive for orphan PV changes (`lock_global_convert`).
- **Dependencies**
  - Core resize helper `pv_resize_single`; per-PV iterator `process_each_pv`.
- **Integration role**
  - Size-adjustment command after underlying block device growth/shrink operations.
- **Risks**
  - Wrong target size can conflict with allocated extents; relies on lower-level validation.
  - Orphan vs VG-owned lock path differences mirror other PV mutators.
- **Study notes**
  - Useful to inspect `pv_resize_single` implementation next for allocation-boundary guarantees.

