# Research: sources/base-system/lvm2/libdm/libdevmapper.pc.in

Source group: `group-003839-b0ad8659a2ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/libdm/.exported_symbols`
- **Purpose:** Minimal exported symbol list (likely default/current ABI surface for selected builds).
- **Important symbols/configuration:** Debug alloc/log symbols (`dm_*_aux*`, `dm_log*`) plus `dm_task_get_info_with_deferred_remove`.
- **Dependencies & integration role:** Ties to libdevmapper symbol-export/versioning pipeline; overlaps with `.Base`.
- **Risks:** If consumed as the only export list, API surface is very narrow; mismatch with headers can break linking.
- **Study notes:** Compare with `.exported_symbols.Base` and versioned files to understand effective ABI.

## `sources/base-system/lvm2/libdm/.exported_symbols.Base`
- **Purpose:** Main base ABI export list for libdevmapper.
- **Important symbols/configuration:** Large API families: task/ioctl (`dm_task_*`), tree (`dm_tree_*`), stats (`dm_stats_*`), report (`dm_report_*`), config (`dm_config_*`), memory/pool/hash/list/string helpers, udev/selinux/system helpers.
- **Dependencies & integration role:** Represents the core contract consumed by LVM2 tools and external apps linking `-ldevmapper`.
- **Risks:** Very broad stable ABI; symbol removals/renames are high-risk. Internal helpers exported here can constrain refactoring.
- **Study notes:** Use this as the anchor list when checking whether APIs are “public” vs internal.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_100`
- **Purpose:** Adds ABI version `DM_1_02_100`.
- **Important symbols/configuration:** `dm_config_value_get_format_flags`, `dm_config_value_set_format_flags`.
- **Dependencies & integration role:** Extends config formatting API while preserving older symbol versions.
- **Risks:** Formatting-flag semantics must remain backward compatible.
- **Study notes:** Trace to config write paths in `libdm-config.c`.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_101`
- **Purpose:** Adds ABI version `DM_1_02_101`.
- **Important symbols/configuration:** `dm_report_value_cache_get/set`.
- **Dependencies & integration role:** Reporting subsystem optimization hooks.
- **Risks:** Cache lifetime/thread-safety assumptions can leak into callers.
- **Study notes:** Review report field callbacks that depend on cache names.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_103`
- **Purpose:** Adds ABI version `DM_1_02_103`.
- **Important symbols/configuration:** Allocation/debug wrappers (`dm_malloc_wrapper`, `dm_free_wrapper`, etc.), bounds/memory dump wrappers.
- **Dependencies & integration role:** Public wrapper entrypoints behind `dm_malloc`/`dm_free` macros.
- **Risks:** Exposing wrapper symbols cements debug instrumentation ABI.
- **Study notes:** Map to `mm/dbg_malloc.c` and macro usage in header.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_104`
- **Purpose:** Major ABI expansion in `DM_1_02_104`.
- **Important symbols/configuration:** Stats region/counter/metric APIs, timestamp helpers, `dm_size_to_string`, report headings, ioctl timestamp support.
- **Dependencies & integration role:** Introduces dm-stats and timing/reporting capabilities used by monitoring/reporting tools.
- **Risks:** Counter interpretation and unit precision changes can cause subtle compatibility issues.
- **Study notes:** This is a key version boundary for stats consumers.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_105`
- **Purpose:** Incremental ABI extension.
- **Important symbols/configuration:** `dm_report_is_empty`, area offset accessors, `dm_timestamp_copy`.
- **Dependencies & integration role:** Small quality-of-life additions for reporting/stats/timestamp usage.
- **Risks:** Low, but callers may assume behavior not present on older runtimes.
- **Study notes:** Guard usage in mixed-version deployments.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_106`
- **Purpose:** Adds precise timestamp feature detection/versioning.
- **Important symbols/configuration:** `dm_message_supports_precise_timestamps`, precise stats queries; re-export of `dm_stats_create_region`.
- **Dependencies & integration role:** Bridges userspace stats API to kernel feature availability.
- **Risks:** Feature probing errors can produce wrong units/data interpretation.
- **Study notes:** Re-exported `dm_stats_create_region` indicates symbol-version evolution.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_107`
- **Purpose:** Histogram-related ABI additions.
- **Important symbols/configuration:** Histogram bounds parse/destroy/string/bin getters; stats histogram support queries; `dm_stats_create_region` versioned again.
- **Dependencies & integration role:** Enables latency histogram workflows on capable kernels.
- **Risks:** Bin-boundary units/ordering mistakes can silently skew analysis.
- **Study notes:** Confirm how bounds parsing handles suffixes and precision upgrades.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_110`
- **Purpose:** Small ABI additions.
- **Important symbols/configuration:** `dm_hold_control_dev`, `dm_report_compact_given_fields`, `dm_tree_node_size_changed`.
- **Dependencies & integration role:** Performance/control-dev optimization and report/tree utilities.
- **Risks:** Holding control dev can affect fd/resource behavior in long-lived daemons.
- **Study notes:** Validate lifecycle around `dm_hold_control_dev`.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_113`
- **Purpose:** Adds mirror status parser export.
- **Important symbols/configuration:** `dm_get_status_mirror`.
- **Dependencies & integration role:** Status parsing for mirror target output.
- **Risks:** Parser must track kernel status string format.
- **Study notes:** Pair with `struct dm_status_mirror` in header.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_124`
- **Purpose:** Adds non-blocking/immediate udev wait API.
- **Important symbols/configuration:** `dm_udev_wait_immediate`.
- **Dependencies & integration role:** Udev sync flow control, especially for event loops.
- **Risks:** Callers must handle incomplete state (`ready=0`) correctly.
- **Study notes:** Compare semantics to blocking `dm_udev_wait`.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_128`
- **Purpose:** Reporting grouping/selection API expansion.
- **Important symbols/configuration:** `dm_report_group_*`, `dm_report_set_selection`.
- **Dependencies & integration role:** Structured output modes (including JSON-style grouping in header).
- **Risks:** Selection/group state machine misuse can produce partial output.
- **Study notes:** Track push/pop discipline and ownership rules.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_129`
- **Purpose:** Stats grouping and bitset parsing additions.
- **Important symbols/configuration:** `dm_bitset_parse_list`, stats group/object/counter/metric/walk helpers.
- **Dependencies & integration role:** Improves aggregation and cursor-driven stats iteration.
- **Risks:** Sparse group/region IDs and cursor state can be misinterpreted.
- **Study notes:** Check iterator macros and current-object semantics in header.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_131`
- **Purpose:** File-extent based stats region creation API.
- **Important symbols/configuration:** `dm_stats_create_regions_from_fd`.
- **Dependencies & integration role:** FIEMAP-backed integration between filesystem extents and dm-stats regions.
- **Risks:** Depends on FS/FIEMAP support and correct fd constraints.
- **Study notes:** Validate failure modes for unsupported filesystems.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_133`
- **Purpose:** Reporting cleanup/output helpers.
- **Important symbols/configuration:** `dm_report_destroy_rows`, `dm_report_group_output_and_pop_all`.
- **Dependencies & integration role:** Buffered/grouped report lifecycle control.
- **Risks:** Incorrect ordering can leak rows or skip output.
- **Study notes:** Review expected call sequences around `dm_report_output`.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_135`
- **Purpose:** Config parser variant export.
- **Important symbols/configuration:** `dm_config_parse_without_dup_node_check`.
- **Dependencies & integration role:** Alternate parse behavior for duplicate-node tolerance.
- **Risks:** Relaxed duplicate checks can mask malformed configs.
- **Study notes:** Use only where duplicate semantics are explicitly desired.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_138`
- **Purpose:** ABI additions around filemapd, bitset traversal, RAID v2 params, and stats fd workflows.
- **Important symbols/configuration:** `dm_bit_get_last/prev`, `dm_filemapd_mode_from_string`, `dm_stats_bind_from_fd`, `dm_stats_start_filemapd`, `dm_stats_update_regions_from_fd`, `dm_tree_node_add_raid_target_with_params_v2`.
- **Dependencies & integration role:** Connects dm-stats to file monitoring daemon and expanded RAID parameter struct.
- **Risks:** Filemapd behavior on rename/unlink is mode-sensitive; RAID v2 struct layout must remain stable.
- **Study notes:** Header docs on filemapd modes are essential for correct daemon behavior.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_141`
- **Purpose:** Percent formatting helper addition.
- **Important symbols/configuration:** `dm_percent_to_round_float`.
- **Dependencies & integration role:** Reporting-friendly percent rounding semantics.
- **Risks:** Display-oriented rounding can be mistaken for raw values.
- **Study notes:** Keep distinction from `dm_percent_to_float`.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_147`
- **Purpose:** Aligned allocation wrapper export.
- **Important symbols/configuration:** `dm_malloc_aligned_wrapper`.
- **Dependencies & integration role:** Supports alignment-sensitive paths via public wrapper.
- **Risks:** ABI now includes alignment behavior expectations.
- **Study notes:** Check allocator backend guarantees and failure handling.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_172`
- **Purpose:** Thin-pool API compatibility extension.
- **Important symbols/configuration:** `dm_tree_node_add_thin_pool_target_v1`.
- **Dependencies & integration role:** Preserves older thin-pool target argument variant.
- **Risks:** Multiple thin-pool entrypoints increase caller confusion.
- **Study notes:** Verify when to use `_v1` vs current API.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_181`
- **Purpose:** IMA measurement support in task API.
- **Important symbols/configuration:** `dm_task_ima_measurement`.
- **Dependencies & integration role:** Security/integrity measurement flag in ioctl task flow.
- **Risks:** Kernel support variance; may silently no-op/fail depending on environment.
- **Study notes:** Trace to ioctl flag wiring in interface layer.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_197`
- **Purpose:** Re-versioning of core run API.
- **Important symbols/configuration:** `dm_task_run`.
- **Dependencies & integration role:** Critical execution entrypoint with updated symbol versioning.
- **Risks:** Runtime/compile-time lib mismatch here is highly disruptive.
- **Study notes:** Cross-check symbol map and compatibility policy for `dm_task_run`.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_202`
- **Purpose:** Section-limited config parsing export.
- **Important symbols/configuration:** `dm_config_parse_only_section`.
- **Dependencies & integration role:** Scoped parsing helper for partial config ingestion.
- **Risks:** Section filtering may hide required defaults/overrides.
- **Study notes:** Review interaction with cascaded config trees.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_213`
- **Purpose:** Broad modern target/API additions.
- **Important symbols/configuration:** Device list compare/destroy/get, writecache/cachevol/vdo/integrity target builders, VDO parsers, RAID failed-device helpers.
- **Dependencies & integration role:** Expands libdevmapper for newer DM targets and richer device enumeration.
- **Risks:** Strong kernel-feature coupling; parsers must track target status format changes.
- **Study notes:** Treat as key boundary for modern storage stack support.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_214`
- **Purpose:** VDO stats parsing extension.
- **Important symbols/configuration:** `dm_vdo_stats_parse`.
- **Dependencies & integration role:** Complements VDO target/status support from prior version.
- **Risks:** Field-label parsing can drift with kernel/userland format changes.
- **Study notes:** Verify `DM_VDO_STATS_BASIC/FULL` paths in header.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_97`
- **Purpose:** Older versioned export checkpoint.
- **Important symbols/configuration:** `dm_task_get_info`.
- **Dependencies & integration role:** Maintains compatibility for foundational info query API.
- **Risks:** None specific beyond ABI continuity.
- **Study notes:** Useful marker of long-lived API stability.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_98`
- **Purpose:** Older versioned export checkpoint.
- **Important symbols/configuration:** `dm_task_get_errno`.
- **Dependencies & integration role:** Preserves errno retrieval ABI.
- **Risks:** Callers may over-rely on errno semantics across kernel versions.
- **Study notes:** Pair with `dm_task_run` behavior docs.

## `sources/base-system/lvm2/libdm/.exported_symbols.DM_1_02_99`
- **Purpose:** Thin-pool read-only control ABI addition.
- **Important symbols/configuration:** `dm_tree_node_set_thin_pool_read_only`.
- **Dependencies & integration role:** Thin-pool tree builder configuration.
- **Risks:** Mode mismatches can impact metadata update expectations.
- **Study notes:** Check ordering relative to pool target creation.

## `sources/base-system/lvm2/libdm/Makefile.in`
- **Purpose:** Build/install rules for `libdm` and `libdevmapper`.
- **Important symbols/configuration:** `SOURCES` list (core modules), shared/static toggles (`@STATIC_LINK@`, `@SHARED_LINK@`), ABI version vars, exported header, `SUBDIRS=dm-tools`, install targets, `libdevmapper.pc`.
- **Dependencies & integration role:** Central compilation unit wiring; includes `make.tmpl`; links interface-specific `libdm-iface.c`.
- **Risks:** Conditional build paths can produce differing artifacts; `.symver_check` ensures `dm_stats_create_region@@` and older `@DM_1_02_106` coexist when relevant.
- **Study notes:** `.symver_check` is key evidence for strict symbol-version compatibility enforcement.

## `sources/base-system/lvm2/libdm/libdevmapper.h`
- **Purpose:** Public C API for libdevmapper (tasks, device tree, stats, reporting, config, utils, memory, udev/selinux integration).
- **Important symbols/configuration:** Core opaque types (`dm_task`, `dm_tree`, `dm_stats`), enums for ioctl/task/flags, extensive target/status structs, memory macros (`dm_malloc` wrappers), iterator macros, udev cookie flags, symbol-stable function declarations.
- **Dependencies & integration role:** Primary ABI contract consumed by LVM2 tools and external applications; maps onto source modules listed in `Makefile.in`.
- **Risks:** Very large API surface; macro-heavy patterns and lifetime rules (especially stats/report/config returned pointers) are easy misuse points; kernel feature dependence for many subsystems.
- **Study notes:** Prioritize lifecycle contracts (`create/bind/populate/destroy`), cursor/walk semantics, and version-sensitive target/status APIs.

## `sources/base-system/lvm2/libdm/libdevmapper.pc.in`
- **Purpose:** `pkg-config` template for downstream build integration.
- **Important symbols/configuration:** `Cflags: -I${includedir}`, `Libs: -L${libdir} -ldevmapper`, private deps (`@SELINUX_PC@`, `@UDEV_PC@`, `-lm`, rt/pthread vars), `Version: @DM_LIB_PATCHLEVEL@`.
- **Dependencies & integration role:** Publishes compile/link metadata for consumers.
- **Risks:** Incorrect private/public dependency classification can break static links or overlink shared users.
- **Study notes:** Compare generated `devmapper.pc` in build outputs for distro-specific substitutions.

## `sources/base-system/lvm2/libdm/libdm-common.c`
- **Purpose:** Core shared implementation for task setup, logging, name mangling/unmangling, node management, sysfs/mountinfo helpers, SELinux hooks, and udev synchronization.
- **Important symbols/configuration:** Global runtime knobs (`_dm_dir`, `_sysfs_dir`, `_name_mangling_mode`, `_default_uuid_prefix`, `_udev_disabled`), constructors/destructors (`dm_lib_init`), logging adapters (`dm_log*`), task setters/getters, node-op queue (`NODE_ADD/DEL/RENAME/READ_AHEAD`), udev cookie semaphore logic, read-ahead sysfs/ioctl paths.
- **Dependencies & integration role:** Bridges high-level API calls to OS facilities (`ioctl`, `sysfs`, `mountinfo`, `mknod`, semaphores, libudev, SELinux) and to other libdm modules (`create_target`, task run/info).
- **Risks:** Concurrency/global-state sensitivity; filesystem race windows around node ops; behavior differences under `UDEV_SYNC_SUPPORT`/SELinux compile flags; name mangling mode pitfalls; complex fallback logic when udev is unavailable.
- **Study notes:** Focus on operation ordering: task setup → cookie flags → run/wait → deferred node-op execution (`update_devs`). Also study mixed mangled/unmangled rejection logic and udev semaphore lifecycle.

## `sources/base-system/lvm2/libdm/libdm-common.h`
- **Purpose:** Internal/shared declarations backing `libdm-common.c`.
- **Important symbols/configuration:** `DEV_NAME/DEV_UUID` macros (prefer mangled fields), mangle/unmangle helpers, node-op API, read-ahead helpers, suspend counters, thin-pool status parser declaration, uname version helper.
- **Dependencies & integration role:** Connects internal modules to common runtime behavior while relying on public types from `libdevmapper.h`.
- **Risks:** Internal macros can hide data-source precedence (mangled vs original), which affects downstream behavior/debugging.
- **Study notes:** Use this header to identify “semi-internal” APIs that are not part of the public header contract.

