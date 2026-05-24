# Research: sources/base-system/lvm2/tools/vgcfgrestore.c

Source group: `group-003878-3ea5eefc634f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/tools/toollib.c`
- **Purpose:** Core shared implementation for LVM CLI tooling: object iteration (`process_each_*`), argument normalization/validation, activation/refresh helpers, tagging, PV creation/removal workflow, and persistence/locking glue.
- **Important symbols/config:** `become_daemon`, `skip_dev_dir`/`extract_vgname`, `vgcreate_params_set_*`, `lv_change_activate`, `get_pool_params`/`get_cache_params`/`get_vdo_settings`/`get_writecache_settings`/`get_integrity_settings`, `process_each_vg|lv|pv`, `pvcreate_each_device`, `persist_start_include`; key flags include `READ_*`, `FAILED_*`, `LOCK_TYPE_*`, `VDO_CHANGE_*`, command rule bits (`lvt_bits`, `lvp_bits`), and config keys via `find_config_tree_*`.
- **Dependencies:** Heavy coupling to metadata/lvmcache (`vg_read`, `lvmcache_*`), locking (`lock_global`, `lockd_vg`), reporting/selection (`report_*`, `log_set_report_*`), device layer (`dev_cache_*`, `label_scan_*`, `device_id_*`), DM config parser (`dm_config_*`), and prompt/CLI arg system (`arg_*`, grouped args).
- **Integration role:** This is the operational backbone used by many commands (`vg*`, `lv*`, `pv*`): command handlers pass callbacks and rely on this file for consistent scanning, selection, lock/read/process/release lifecycle, plus standardized return-code and cmdlog reporting.
- **Risks:** Very large, stateful, cross-cutting file; subtle behavior from skip/notfound/error triage (`_ignore_vg`), duplicate VG/PV handling, lockd/local VG transitions, and prompt-time unlock/relock windows in `pvcreate_each_device`; several static/global behaviors (e.g., clustered advice print-once) and many command-path conditionals increase regression risk.
- **Study notes:** Best read by domains: (1) iteration framework (`process_each_*`), (2) command-rule enforcement (`_check_lv_types`, `_check_lv_rules`), (3) storage option parsers (thin/cache/vdo/writecache/integrity), (4) PV create/remove state machine with prompt and rescan phases.

## `sources/base-system/lvm2/tools/toollib.h`
- **Purpose:** Public interface for `toollib.c`; defines callback-driven processing APIs and helper utilities consumed by command implementations.
- **Important symbols/config:** `struct processing_handle` (selection/report context, `custom_handle`, historical-LV behavior), callback typedefs (`process_single_*`, `check_single_lv_fn_t`), and exported helpers for VG/LV/PV traversal, parameter parsing, activation, tag changes, major/minor validation, PV creation, and PR start inclusion.
- **Dependencies:** Includes metadata/report headers; relies on concrete types from wider LVM codebase (`cmd_context`, `volume_group`, `logical_volume`, etc.).
- **Integration role:** Contract layer between command files (e.g., `vgcfgbackup.c`) and reusable traversal/validation logic in `toollib.c`.
- **Risks:** API breadth encourages tight coupling; `processing_handle` semantics (especially selection/report dual-path behavior) are easy to misuse if caller intent (display vs action) is not explicit.
- **Study notes:** Read the selection commentary in this header first; it explains why some code paths intentionally bypass internal selection reporting.

## `sources/base-system/lvm2/tools/tools.h`
- **Purpose:** Central tools umbrella header: pulls in tool/library headers and declares command entrypoints plus argument access/validation APIs.
- **Important symbols/config:** argument storage (`struct arg_values`, `arg_value_group_list`), arg query APIs (`arg_is_set`, `arg_*_value`, grouped variants), option flags (`ARG_*`), and broad command prototypes (`lvchange_*`, `vgchange_*`, `lvconvert_*`, displays, polling).
- **Dependencies:** Aggregates many subsystems (activate, lvmcache, locking/lvmlockd, config, metadata, display, device, reporting/notify).
- **Integration role:** Shared compile-time interface for most `tools/` command sources; binds command parser/runtime to backend operations.
- **Risks:** High include fan-in and many global declarations make compile-time and architectural coupling strong; changes here can ripple widely.
- **Study notes:** Treat this as an index: use it to find command entrypoints and arg helpers, then dive into specific command source files.

## `sources/base-system/lvm2/tools/vals.h`
- **Purpose:** Declarative registry of value types accepted by command options/positionals, including parser function mapping and usage text.
- **Important symbols/config:** `val(...)` table entries (`*_VAL` enums), parser associations (`yes_no_arg`, `size_*_arg`, `locktype_arg`, etc.), usage strings, and compile-time lock-type exposure via `LOCKDSANLOCK_SUPPORT` / `LOCKDDLM_SUPPORT` / `LOCKDIDM_SUPPORT`.
- **Dependencies:** Consumed by command/arg definition machinery (e.g., `args.h`/command defs) and parser implementations referenced in `tools.h`.
- **Integration role:** Drives both parsing semantics and CLI help surface; effectively the type system for option values.
- **Risks:** Parser behavior and usage text can diverge (noted in comments); feature-gated lock type strings can differ by build, affecting UX/docs consistency.
- **Study notes:** Useful for understanding accepted syntax quickly, especially where commands later do additional ad hoc validation.

## `sources/base-system/lvm2/tools/vgcfgbackup.c`
- **Purpose:** Implements `vgcfgbackup` command: back up VG metadata either to default archive path or user file template.
- **Important symbols/config:** `_expand_filename` (template expansion with `%s` VG name, restricted by `security_level()`), `_vg_backup_single` callback, `vgcfgbackup` command wrapper using `process_each_vg`; uses `handle->custom_handle` to track last filename and prevent same-file collisions.
- **Dependencies:** `process_each_vg`, backup APIs (`backup_to_file`, `backup_enable`, `backup`), VG health checks (`vg_missing_pv_count`, `vg_has_unknown_segments`), and arg APIs (`file_ARG`).
- **Integration role:** Thin command adapter over generic VG iteration framework from `toollib`.
- **Risks:** When no `-f`, backup is intentionally refused for missing PVs/unknown segments; with filename template misuse, multiple VGs may collide unless `%s` is used.
- **Study notes:** Good example of using `processing_handle.custom_handle` to pass per-run mutable state into per-VG callback.

## `sources/base-system/lvm2/tools/vgcfgrestore.c`
- **Purpose:** Implements `vgcfgrestore` command: restore VG metadata from archive/file, with preflight checks and locking.
- **Important symbols/config:** `_check_all_dm_devices` scans active DM devices for the target VG; `vgcfgrestore` validates single VG input (except list mode), supports `--list` display path, prompts if active LVs exist unless `--yes`, then performs global/VG locking and restore (`backup_restore*`).
- **Dependencies:** Device-mapper task API (`dm_task_create/run/get_names`), name split (`dm_split_lvm_name`), lock APIs (`lock_global`, `lock_vol`), scan/hints (`clear_hint_file`, `lvmcache_label_scan`), restore APIs (`backup_restore`, `backup_restore_from_file`).
- **Integration role:** Safety-oriented restore front-end that coordinates user confirmation, lock ordering, scan freshness, and backend restore execution.
- **Risks:** Restoring with active LVs is allowed after confirmation and can create metadata/runtime mismatch (explicitly warned); active-device check failure is non-fatal (warning), so operator judgment is still required.
- **Study notes:** Control flow is straightforward: input validation/list mode -> active LV check/prompt -> lock+scan -> restore -> unlock/error handling.

