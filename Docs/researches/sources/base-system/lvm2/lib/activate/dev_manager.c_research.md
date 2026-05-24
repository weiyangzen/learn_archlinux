# Research: sources/base-system/lvm2/lib/activate/dev_manager.c

Source group: `group-003797-dffa62313c39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/activate/activate.c`
- **Purpose:** High-level LVM activation control plane: activation toggling, LV info/status queries, suspend/resume/activate/deactivate flows, and dmeventd monitoring orchestration.
- **Important symbols/config:**
  - `_activation` global switch (`set_activation`, `activation`).
  - LV filters: `activation/volume_list`, `activation/auto_activation_volume_list`, `activation/read_only_volume_list` via `_lv_passes_volumes_filter`.
  - Core paths: `_lv_info`, `lv_info_with_seg_status`, `_lv_suspend`, `_lv_resume`, `_lv_activate`, `lv_deactivate`.
  - Retry knobs: `OPEN_COUNT_CHECK_RETRIES`, `OPEN_COUNT_CHECK_USLEEP_DELAY`.
  - Compile-time branches: `#ifndef DEVMAPPER_SUPPORT` stubs; `#ifdef DMEVENTD` monitor registration logic.
- **Dependencies:** `dev_manager.*` for DM ioctls/tree actions, `fs.*` for udev-cookie/symlink sync, metadata/segtype/tag helpers, locking/signal/config subsystems, libdevmapper event API.
- **Integration role:** Entry point used by command layer for all runtime LV state transitions and state inspection; wraps low-level DM mechanics with policy and metadata-aware special cases (thin/snapshot/raid/vdo/cache).
- **Risks:**
  - Very branch-heavy type-specific logic; behavior drift risk across LV types.
  - Global/process state (`_activation`, critical-section flow, cookie sync) is sensitive to ordering.
  - Workarounds (`-real` UUID orphan handling, missing subdev cleanup hacks) indicate technical debt.
  - Mixed “best-effort” paths (log+continue) can mask partial failures.
- **Study notes:** Trace suspend/resume against `critical_section_inc/dec`, `fs_ensure_cookie/fs_unlock`, and `monitor_dev_for_events` to understand correctness under failures and interrupts.

## `sources/base-system/lvm2/lib/activate/activate.h`
- **Purpose:** Public activation-layer API and shared data contracts.
- **Important symbols/config:**
  - Status structs: `lvinfo`, `lv_seg_status`, `lv_with_info_and_seg_status`.
  - Behavior flags: `struct lv_activate_opts` (`origin_only`, `revert`, `read_only`, `noscan`, `temporary`, etc.).
  - Target/module name constants (`TARGET_NAME_*`, `MODULE_NAME_*`).
  - Main APIs: activation lifecycle, status queries, event monitoring, filters.
- **Dependencies:** Metadata-exported types and DM status structs consumed by callers and `dev_manager`.
- **Integration role:** Boundary between command/metadata code and activation implementation; defines consistent semantics for caller-visible operations.
- **Risks:** Large surface area with many special-purpose APIs; option-flag combinations can be misused without strict call discipline.
- **Study notes:** Keep `lv_activate_opts` semantics and “caller must `dm_pool_destroy(...->mem)`” ownership rules in mind.

## `sources/base-system/lvm2/lib/activate/dev_manager.c`
- **Purpose:** Low-level device-mapper execution engine and dependency-tree builder for activation/suspend/deactivate, plus target status/message parsing.
- **Important symbols/config:**
  - `struct dev_manager` runtime context (`activation`, `suspend`, `flush_required`, `track_pending_delete`, `track_pvmove_deps`).
  - `_setup_task_run` central DM task helper.
  - Status parsing path: `_info_run` + `_get_segment_status_from_target_params`.
  - Usability guards: `dm_device_is_usable` and helpers for blocked mirrors, suspended snapshots, unusable thin pools, frozen RAID.
  - Tree orchestration: `_create_partial_dtree`, `_add_lv_to_dtree`, `_add_new_lv_to_dtree`, `_tree_action`.
  - Udev mode handling: `_init_udev_fallback`, `_get_udev_flags`.
  - External metadata checks via callbacks (`thin_check`, `cache_check` executables).
- **Dependencies:** libdevmapper task/tree APIs, activation/fs/config layers, segtype ops callbacks, command context settings.
- **Integration role:** Implements the concrete DM table/device operations that `activate.c` delegates to.
- **Risks:**
  - Extensive string/params parsing (`sscanf`, target params) is format-fragile.
  - Complex recursive tree composition (snapshots/thin/cache/pvmove/pending-delete) is hard to reason about.
  - External tool callbacks introduce runtime/environment dependency variance.
  - Compatibility paths for old UUID formats and suffixes increase edge-case complexity.
- **Study notes:** Start from `_tree_action` for lifecycle flow, then drill into `_add_new_lv_to_dtree` and `_add_segment_to_dtree` for object graph expansion rules.

## `sources/base-system/lvm2/lib/activate/dev_manager.h`
- **Purpose:** Interface for DM management operations used by activation layer.
- **Important symbols/config:** Constructor/destructor, info/status query APIs, lifecycle APIs (`activate/preload/suspend/deactivate`), utility helpers (`dev_manager_check_prefix_dm_major_minor`, `get_crypt_table_offset`).
- **Dependencies:** Forward declarations for metadata/DM types; shared with `activate.c`.
- **Integration role:** Encapsulates low-level DM responsibilities behind a stable contract for activation logic.
- **Risks:** Contract correctness depends on caller honoring ownership and existence semantics (`exists` out-params, mempool-backed status objects).
- **Study notes:** Compare declared APIs with `activate.c` call sites to map high-level policy to low-level execution.

## `sources/base-system/lvm2/lib/activate/fs.c`
- **Purpose:** Filesystem-facing device-node/symlink management and udev synchronization/cookie handling for activation transactions.
- **Important symbols/config:**
  - Global transaction state: `_fs_cookie`, `_fs_create`, queued `_fs_ops`.
  - Node/link operations: `_mk_dir`, `_mk_link`, `_rm_link`, `fs_add_lv`, `fs_del_lv`, `fs_rename_lv`.
  - Deferred operation stack in prioritized sections (`_stack_fs_op`, `_pop_fs_ops`).
  - Synchronization gate: `fs_unlock` waits on udev cookie and then applies deferred ops.
- **Dependencies:** libdevmapper udev helpers, command settings (`udev_rules`, `udev_sync`), file/SELinux helpers.
- **Integration role:** Ensures `/dev/<vg>/<lv>` and mapper naming side effects stay consistent with DM actions and udev timing.
- **Risks:**
  - Global mutable state is process-wide and order-sensitive.
  - TOCTOU/file-system race windows exist (partly acknowledged via comments).
  - Fallback behavior when udev is late/misconfigured can cause temporary naming divergence.
- **Study notes:** Follow cookie lifecycle (`fs_ensure_cookie` → DM ops set cookie → `fs_unlock`) to understand when name updates are guaranteed visible.

## `sources/base-system/lvm2/lib/activate/fs.h`
- **Purpose:** Private activate-unit FS API declarations.
- **Important symbols/config:** add/delete/rename LV links, cookie getters/setters, queued-op helpers (`fs_set_create`, `fs_has_non_delete_ops`).
- **Dependencies:** metadata types and cmd context types.
- **Integration role:** Narrow interface used mainly by `activate.c` and `dev_manager.c` to coordinate naming/sync side effects.
- **Risks:** Minimal; main risk is misuse of sequencing (calling unlock/cookie helpers incorrectly).
- **Study notes:** `fs_unlock` declaration is intentionally surfaced via `activate.h` to keep `fs.h` mostly internal.

## `sources/base-system/lvm2/lib/activate/targets.h`
- **Purpose:** Tiny shared declaration for segment-area mapping helper used by target builders.
- **Important symbols/config:** `add_areas_line(...)` prototype.
- **Dependencies:** forward declarations for `dev_manager`, `lv_segment`, `dm_tree_node`.
- **Integration role:** Lets segtype target code call a common area-to-dm-target mapping routine implemented in `dev_manager.c`.
- **Risks:** Small API, but correctness is critical because it controls how missing/partial areas map to real/null/error targets.
- **Study notes:** Read alongside `add_areas_line` implementation for degraded/partial activation behavior.

