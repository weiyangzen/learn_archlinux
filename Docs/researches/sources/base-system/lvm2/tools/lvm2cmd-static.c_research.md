# Research: sources/base-system/lvm2/tools/lvm2cmd-static.c

Source group: `group-003875-bf195929031f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/tools/lvcreate.c`
- **Purpose:** Core `lvcreate` command implementation: parses CLI/options, resolves LV/pool/snapshot/cache/VDO type, validates constraints, computes extents, and executes create flow per VG.
- **Important symbols/config:** `lvcreate_params`, `lvcreate_cmdline_params`; `_lvcreate_params`, `_lvcreate_name_params`, `_update_extents_params`, `_determine_snapshot_type`, `_determine_cache_argument`, `_check_*` validators; segment-type gates (`seg_is_*`, `segtype_is_*`), percent sizing (`PERCENT_*`), config lookups via `find_config_tree_*`.
- **Dependencies:** Heavy use of tool-layer helpers (`arg_*`, `process_each_vg`, `init_processing_handle`), LV/VG lookup/manipulation (`find_lv`, `lv_create_single`), thin/cache/VDO parameter helpers, activation/locking (`lockd_lvcreate_prepare/done`), metadata spare handling.
- **Integration role:** Main creation path used by `lvcreate` plus “create then attach cache/writecache” wrappers (`_lvcreate_and_attach_cmd`), and participates in command-dispatch variants defined in `lvmcmdline.c`.
- **Risks:** Complex option interaction matrix and mode switching (snapshot↔thin, cache origin vs cache pool) can cause subtle regressions; many “FIXME” areas around raid/percent math and syntax ambiguity; behavior depends on runtime kernel target availability and config defaults.
- **Study notes:** Follow lifecycle in order: `_lvcreate_params` → `process_each_vg(..._lvcreate_single)` → type resolution with VG open → extent adjustments → `lv_create_single`; pay attention to when command-line parsing defers decisions until VG context exists.

## FILE: `sources/base-system/lvm2/tools/lvdisplay.c`
- **Purpose:** Implements `lvdisplay` output modes.
- **Important symbols/config:** `_lvdisplay_colon_single`, `_lvdisplay_general_single`; dispatchers `lvdisplay_colon_cmd`, `lvdisplay_general_cmd`, `lvdisplay_columns_cmd`.
- **Dependencies:** `process_each_lv`, visibility checks (`lv_is_visible`, `all_ARG`), display helpers (`lvdisplay_colons`, `lvdisplay_full`, `lvdisplay_segments`), and `lvs()` for columns mode.
- **Integration role:** Thin frontend layer mapping command variants to output format.
- **Risks:** Minimal logic; primary risk is inconsistent behavior across display backends rather than local defects.
- **Study notes:** `lvdisplay()` default stub intentionally errors because command definitions use specific variant entry points.

## FILE: `sources/base-system/lvm2/tools/lvextend.c`
- **Purpose:** Compatibility wrapper command.
- **Important symbols/config:** `lvextend()` directly calls `lvresize_cmd`.
- **Dependencies:** `lvresize.c` does real parsing/logic.
- **Integration role:** Keeps command-name entry while sharing resize engine.
- **Risks:** None local; behavior changes track `lvresize_cmd`.
- **Study notes:** Check command enum routing in `lvmcmdline.c` for actual variant semantics.

## FILE: `sources/base-system/lvm2/tools/lvm-static.c`
- **Purpose:** Static-binary entry point.
- **Important symbols/config:** `main()` calls `init_is_static(1)` then `lvm2_main`; `lvm_shell()` stub returns 0.
- **Dependencies:** `lvm2cmdline.h` (`lvm2_main`) and global static-mode init.
- **Integration role:** Enables static build behavior and startup path separation from dynamic binary.
- **Risks:** Low; mainly compile/link mode differences.
- **Study notes:** Compare with `lvm.c` and static init helpers in `lvm2cmd-static.c`.

## FILE: `sources/base-system/lvm2/tools/lvm.c`
- **Purpose:** Main dynamic CLI entry and interactive shell implementation (when readline/editline enabled).
- **Important symbols/config:** `main()` → `lvm2_main`; interactive helpers `_completion`, `_list_cmds`, `_list_args`, history read/write, `lvm_shell()` REPL loop with command log report handling.
- **Dependencies:** Readline/editline APIs, command metadata (`cmdline_context`), report/log subsystems (`dm_report_*`, `report_cmdlog`), parser `lvm_split`, executor `lvm_run_command`.
- **Integration role:** User-facing interactive execution layer, tab-completion and history glue on top of command dispatcher.
- **Risks:** REPL state management complexity (report selection reset, lastlog behavior); input parsing edge cases; compile-time feature variability.
- **Study notes:** Shell mode path is separate from single-command `lvm2_main` flow; logging/report grouping logic is key for correct shell output.

## FILE: `sources/base-system/lvm2/tools/lvm2cmd-static.c`
- **Purpose:** Static-library flavor of public init API.
- **Important symbols/config:** `lvm2_init()` and `lvm2_init_threaded()` call `cmdlib_lvm2_init(1, ...)`.
- **Dependencies:** `cmdlib_lvm2_init` in `lvmcmdlib.c`.
- **Integration role:** Exposes liblvm2cmd API for static compile mode.
- **Risks:** Low; compile-mode flag plumbing only.
- **Study notes:** Diff vs `lvm2cmd.c` is just `static_compile` flag value.

## FILE: `sources/base-system/lvm2/tools/lvm2cmd.c`
- **Purpose:** Shared-library flavor of public init API + shell stub.
- **Important symbols/config:** `lvm2_init()` / `lvm2_init_threaded()` with `cmdlib_lvm2_init(0, ...)`; stub `lvm_shell`.
- **Dependencies:** `lvmcmdlib.c`, exported header contract (`lvm2cmd.h`).
- **Integration role:** ABI entrypoints for embedding LVM commands.
- **Risks:** Low locally; ABI stability matters.
- **Study notes:** Runtime behavior mostly in `lvmcmdlib.c` + `lvmcmdline.c`.

## FILE: `sources/base-system/lvm2/tools/lvm2cmd.h`
- **Purpose:** Public C API/ABI declaration for liblvm2cmd users.
- **Important symbols/config:** Log callback type `lvm2_log_fn_t`; log levels; return-code constants; API functions (`lvm2_init`, `lvm2_run`, `lvm2_exit`, logging/monitoring controls).
- **Dependencies:** Consumers rely on these stable symbols/macros.
- **Integration role:** Contract boundary between external callers and internal command engine.
- **Risks:** Any semantic drift between constants/comments and internal codes breaks integrations.
- **Study notes:** Return constants map directly to internal `ECMD_*`/`E*` codes.

## FILE: `sources/base-system/lvm2/tools/lvm2cmdline.h`
- **Purpose:** Internal command-line engine interface.
- **Important symbols/config:** `cmdline_context` structure and core functions (`lvm2_main`, `lvm_run_command`, `lvm_register_commands`, `lvm_split`, init/fin).
- **Dependencies:** Used by CLI binaries and cmdlib wrappers.
- **Integration role:** Shared internal API connecting startup, parsing, registration, and execution layers.
- **Risks:** Structural coupling: changes to command tables/types ripple widely.
- **Study notes:** Distinct from public `lvm2cmd.h`; this header is internal tooling glue.

## FILE: `sources/base-system/lvm2/tools/lvmcmdlib.c`
- **Purpose:** Implements public lib interface behavior (`lvm2_run`, init/exit/logging wrappers).
- **Important symbols/config:** `cmdlib_lvm2_init`, `lvm2_run`, `lvm2_disable_dmeventd_monitoring`, `lvm2_log_level`, `lvm2_log_fn`, `lvm2_exit`.
- **Dependencies:** `init_lvm`, `lvm_register_commands`, `lvm_run_command`, split/parser; special internal commands for memlock/dmeventd env.
- **Integration role:** Bridge for embedded callers to execute command strings with reusable handle or one-off mode.
- **Risks:** String command splitting/quoting limits; special pseudo-commands (`_memlock_*`) are implicit behavior that callers may not expect.
- **Study notes:** One-off mode auto-inits and auto-exits; handle mode preserves context for repeated calls.

## FILE: `sources/base-system/lvm2/tools/lvmcmdline.c`
- **Purpose:** Central command framework: command registration, option parsing, command variant matching, configuration/profile application, environment setup, and command execution lifecycle.
- **Important symbols/config:** Global `commands[]`, `_cmdline`, `_command_functions`; parser helpers (`arg_*`, value parsers), `_find_command`, `_process_command_line`, `_get_current_settings`, `_prepare_profiles`, `_init_lvmlockd`, `lvm_run_command`, `lvm2_main`.
- **Dependencies:** Massive cross-module dependencies: command definition generator (`define_commands`), config trees, locking, device scanning, report/logging, filters, profiles, lvmlockd, hints, multipath, notifier.
- **Integration role:** Dispatcher and policy center for virtually all tools; maps raw argv to specific command function and runtime context.
- **Risks:** High complexity in matching heuristics and synonym merging; command variant selection errors can silently route to wrong semantics; many side effects (refresh, locks, profiles) make regression impact broad.
- **Study notes:** Two key phases: “parse/match” (`_process_command_line` + `_find_command`) and “execute with finalized settings” (`_get_current_settings` → init subsystems → call resolved fn). This file is the best entry for understanding global command behavior.

## FILE: `sources/base-system/lvm2/tools/lvmdevices.c`
- **Purpose:** Implements `lvmdevices` management of the devices file (list/check/update/add/remove by dev/pvid/id) and consistency checking.
- **Important symbols/config:** `_search_devs_for_pvids`, `_print_check`, `lvmdevices`; operations gated by args (`check`, `update`, `adddev`, `deldev`, `addpvid`, `delpvid`, `addid`, `listids`, etc.).
- **Dependencies:** Device cache/iterators, label read (`label_read_pvid`), device-id subsystem (`device_ids_*`), filters, file locking/touch/write, multipath detection.
- **Integration role:** Maintains persistent device identity mapping used by broader scanning/selection workflows.
- **Risks:** Race and consistency issues around device changes, duplicate/moved PVIDs, filtered devices, multipath components; update logic is intricate and stateful.
- **Study notes:** `check/update` path is most complex; read it as stages: load file → match IDs/devs → validate/filter/PVID checks → optional mutation/write.

## FILE: `sources/base-system/lvm2/tools/lvmdiskscan.c`
- **Purpose:** Scans block devices and reports disks/partitions and which are LVM PVs.
- **Important symbols/config:** `_get_max_dev_name_len`, `_check_device`, counters (`_disks_found`, `_pv_*`), `lvmdiskscan`.
- **Dependencies:** Device iterator/filter pipeline, `label_scan`, `lvmcache_has_dev_info`, `dev_get_size`, display helpers.
- **Integration role:** Diagnostic inventory command, not metadata mutator.
- **Risks:** Heuristic disk-vs-partition split by trailing digit may misclassify some naming schemes.
- **Study notes:** `--lvmpartition` reduces output scope to LVM devices only.

## FILE: `sources/base-system/lvm2/tools/lvpoll.c`
- **Purpose:** Polling command for long-running LV operations (pvmove/convert/merge/thin-merge).
- **Important symbols/config:** poll function tables (`_pvmove_fns`, `_convert_fns`, `_merge_fns`, `_thin_merge_fns`), `_set_daemon_parms`, `_poll_lv`, `lvpoll`.
- **Dependencies:** lvmpolld interfaces (`wait_for_single_lv`), poll operation names/constants, mirror/merge progress callbacks.
- **Integration role:** User entry for polling daemon-backed operation progress/completion/abort handling.
- **Risks:** Operation type mismatch or missing required `--polloperation` yields hard failure; depends on daemon and metadata state.
- **Study notes:** `--interval` sign handling is meaningful (`+` affects `wait_before_testing`).

## FILE: `sources/base-system/lvm2/tools/lvreduce.c`
- **Purpose:** Compatibility wrapper for reduce command.
- **Important symbols/config:** `lvreduce()` calls `lvresize_cmd`.
- **Dependencies:** Shared resize engine.
- **Integration role:** Command alias preserving historical CLI.
- **Risks:** None local.
- **Study notes:** Real behavior controlled by command enum path in `_lvresize_params`.

## FILE: `sources/base-system/lvm2/tools/lvremove.c`
- **Purpose:** Implements LV removal over explicit args or selection expression.
- **Important symbols/config:** `lvremove()`, `lvremove_params` with `removed_uuids` tracking.
- **Dependencies:** `process_each_lv(...lvremove_single)`, processing handle lifecycle, optional device-id cleanup (`device_id_lvremove`).
- **Integration role:** Removal frontend plus post-remove device-id bookkeeping when scanning/devices-file features are enabled.
- **Risks:** Selection-based removals and historical-LV inclusion increase blast radius if filters are wrong.
- **Study notes:** Sets `handles_missing_pvs=1` and `include_historical_lvs=1`, so it intentionally operates in degraded/history-aware contexts.

## FILE: `sources/base-system/lvm2/tools/lvrename.c`
- **Purpose:** Renames live or historical LVs with validation and VG-scoped execution.
- **Important symbols/config:** `lvrename_params`, `_historical_lv` dummy object, `_lvrename_single`, `lvrename`.
- **Dependencies:** VG/LV lookup (`find_lv`, `find_historical_glv`), lockd transient LV lock (`lockd_lv`), rename core (`lv_rename`), name validators.
- **Integration role:** Command-layer checks before metadata mutation; includes special historical LV path with `HISTORICAL_LV_PREFIX`.
- **Risks:** Ambiguity around old/new name prefixes and VG extraction; rename blocked for RAID image/metadata/tracking states.
- **Study notes:** Historical rename is modeled via synthetic `logical_volume` wrapper, not a separate rename backend.

## FILE: `sources/base-system/lvm2/tools/lvresize.c`
- **Purpose:** Shared engine for `lvextend`/`lvreduce`/`lvresize` variants, including filesystem-aware resize policies and metadata resize paths.
- **Important symbols/config:** `_lvresize_params`, `_lv_extend_policy`, `_lvresize_single`, `lvextend_policy_cmd`, `lvresize_cmd`; fs controls (`--fs`, `--fsmode`, `--resizefs`, `--nofsck`), policy mode (`--use-policies`).
- **Dependencies:** Core `lv_resize`, LV/pool policy calculators, PV list builder, process framework (`process_each_lv`), lockd refresh for fs path.
- **Integration role:** Central resize behavior; command variant behavior selected via `cmd->command->command_enum`.
- **Risks:** Many mode-dependent semantics (size vs extents, sign/percent, fs handling with/without blkid support); retry loop for VG changes indicates known concurrency window during fs operations.
- **Study notes:** Read `_lvresize_params` first to understand command flavor normalization; most “what command means” logic lives there.

## FILE: `sources/base-system/lvm2/tools/lvscan.c`
- **Purpose:** Scans/report LVs with activation/snapshot state.
- **Important symbols/config:** `_lvscan_single`, `lvscan`; checks `lv_info`, snapshot percent for COW LVs, visibility (`all_ARG`).
- **Dependencies:** `process_each_lv`, LV state helpers (`lv_is_cow`, `lv_is_origin`), output formatters.
- **Integration role:** Lightweight status-reporting command.
- **Risks:** Runtime state can race with activation changes; snapshot-percent invalid handling intentionally downgrades “active” state.
- **Study notes:** `--cache` path is deprecated/no-op warning due to lvmetad removal.

