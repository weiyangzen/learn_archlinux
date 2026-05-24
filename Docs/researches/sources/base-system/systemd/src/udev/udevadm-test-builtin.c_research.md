# Research: sources/base-system/systemd/src/udev/udevadm-test-builtin.c

Source group: `group-008870-1cb2ce2a0a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/udev/udevadm-info.c`
- Purpose: Implements `udevadm info` modes: direct query, attribute walk, DB export, tree view, device-id lookup for file, and DB cleanup.
- Important symbols/config: `ActionType`, `QueryType`, global `arg_*` option state, `TREE_DEPTH_MAX`, `parse_argv()`, `query_device()`, `export_devices()`, `print_tree()`, `cleanup_db()`.
- Dependencies: `sd-device` enumeration/introspection, `sd-json` output, internal helpers (`find_device`, `parse_key_value_argument`, enumerator-private APIs, pager/options utilities).
- Integration role: Core read/query surface for udev metadata; shares matching/filter semantics with trigger/export workflows and common helpers from `udevadm-util`.
- Risks: `cleanup_db()` deletes files under `/run/udev/*` and must stay conservative; tree/attribute walks may be expensive; mixed output modes (`--json`, `--export`, `--value`) require strict option validation; multiple asserts assume normalized `/dev`/`/sys` paths.
- Study notes: Attribute filtering intentionally skips path-like/nonprintable sysattrs and known redundant fields; JSON and text paths are parallel implementations worth diffing for behavior parity.

### `sources/base-system/systemd/src/udev/udevadm-lock.c`
- Purpose: Implements `udevadm lock` to acquire BSD locks on resolved block devices and run a command while locks are held.
- Important symbols/config: `arg_timeout_usec`, `arg_devices`/`arg_backing`, `find_devno()`, `lock_device()`, `verb_lock_main()`, `--print` mode, timeout handling with absolute `deadline`.
- Dependencies: block-device resolution (`path_get_whole_disk`, `devname_from_devnum`), lock helpers (`lock_generic*`), process helpers (`pidref_safe_fork`, signal handling), FD lifetime via `FDSet`.
- Integration role: Safety tool for scripts/services that need exclusive access to disks or backing devices around external commands.
- Risks: Partial lock acquisition across multiple devices can fail mid-sequence; timeout semantics are per lock attempt against one shared deadline; command execution errors are deferred to child exit status.
- Study notes: Dedup/sort of `dev_t` is explicit so binary search stays valid after each insert.

### `sources/base-system/systemd/src/udev/udevadm-monitor.c`
- Purpose: Implements `udevadm monitor` for live kernel and/or udev event streams.
- Important symbols/config: `arg_show_property`, `arg_print_kernel`, `arg_print_udev`, tag/subsystem filter containers, `setup_monitor()`, `device_monitor_handler()`.
- Dependencies: `sd_device_monitor`, `sd_event`, filter APIs (`subsystem/devtype`, tag), chroot detection.
- Integration role: Runtime observability/debug entrypoint for event flow before and after udev rule processing.
- Risks: High event volume can flood stdout; filter correctness depends on user-provided subsystem/devtype parsing; no structured output mode here.
- Study notes: Output timestamps use `CLOCK_MONOTONIC`; default behavior enables both kernel and udev streams if neither is explicitly selected.

### `sources/base-system/systemd/src/udev/udevadm-settle.c`
- Purpose: Implements `udevadm settle` to wait until udev queue drains (optionally also exit early if a file appears).
- Important symbols/config: `arg_timeout_usec` default 120s, `arg_exists`, `check()`, `on_inotify()`, deprecation path `emit_deprecation_warning()`.
- Dependencies: `sd_event` + inotify, `udev_queue_is_empty()`, `udev_ping()`, systemd D-Bus for dependency introspection in deprecation warning.
- Integration role: Legacy synchronization primitive for boot/service ordering; now explicitly marked deprecated.
- Risks: Behavior depends on daemon liveness and queue visibility; deprecation warning path may fail soft when D-Bus unavailable; timeout is critical to avoid indefinite waits.
- Study notes: Root users probe daemon readiness with ping; non-root users only check `/run/udev/control`.

### `sources/base-system/systemd/src/udev/udevadm-test-builtin.c`
- Purpose: Implements `udevadm test-builtin` to run one builtin udev command against a device/action context.
- Important symbols/config: `arg_action`, `arg_command`, `arg_syspath`, `udev_builtin_lookup()`, `udev_builtin_run()`.
- Dependencies: builtin registry/runtime (`udev-builtin.*`), device resolution helper `find_device_with_action()`, event object creation.
- Integration role: Narrow debugging tool for builtin command behavior without full rule pipeline.
- Risks: Simulated context may diverge from live daemon environment; unknown command/action handling is strict.
- Study notes: For non-remove actions, it clones DB-backed state (`device_clone_with_db`) to support builtins like link setup.

### `sources/base-system/systemd/src/udev/udevadm-test.c`
- Purpose: Implements `udevadm test` for simulated end-to-end rule execution on one device event.
- Important symbols/config: `arg_action`, `arg_resolve_name_timing`, `arg_extra_rules_dir`, `arg_verbose`, `arg_json_format_flags`, `udev_rules_load()`, `udev_event_execute_rules()`, `dump_event()`.
- Dependencies: rule engine (`udev-rules`), event/builtin subsystems, device helper APIs, logging + JSON formatting.
- Integration role: Primary offline diagnostics path for rule matching and property outcomes.
- Risks: Explicitly does not execute `RUN=` programs; simulation can differ from live runtime state; signal mask manipulation must remain correct.
- Study notes: `device_seal(dev)` intentionally avoids DB reads to keep simulation input deterministic from sysfs/uevent.

### `sources/base-system/systemd/src/udev/udevadm-trigger.c`
- Purpose: Implements `udevadm trigger` to emit synthetic uevents for selected devices/subsystems, optionally waiting for completion.
- Important symbols/config: `ScanType`, filters (`arg_*_match`), `arg_action`, `arg_settle`, `arg_uuid`, `arg_ping`, `exec_list()`, `device_monitor_handler()` for settle UUID tracking.
- Dependencies: device enumerator + monitor, `sd_id128` UUID generation/tracking, `udev_ping()`, parser helper `parse_key_value_argument()`.
- Integration role: Reconciliation/rescan tool used after rule changes, device namespace changes, or startup recovery.
- Risks: Non-fatal per-device errors can produce partial trigger success; `-w/--settle` has no explicit timeout in this file; read-only sysfs (`-EROFS`) aborts whole run.
- Study notes: Settle mode correlates completion by trigger UUID, not just “any event happened,” which improves correctness under noisy event streams.

### `sources/base-system/systemd/src/udev/udevadm-util.c`
- Purpose: Shared helpers for `udevadm` verbs: device lookup, action parsing, daemon ping, and rules-file discovery.
- Important symbols/config: `find_device()`, `find_device_with_action()`, `parse_device_action()`, `parse_resolve_name_timing()`, `parse_key_value_argument()`, `udev_ping()`, `search_rules_files()`.
- Dependencies: `sd-device`, systemd D-Bus client APIs, varlink + legacy udev control socket, conf-file discovery/chasing utilities.
- Integration role: Cross-cutting utility layer used by info/trigger/test/verify and others for consistent parsing and lookup behavior.
- Risks: Unit-name device lookup has fallback behavior differences depending on D-Bus availability; key/value parser enforces `filename_is_valid()` on keys; masked rules handling can surprise users if not understood.
- Study notes: `udev_ping()` prefers varlink and explicitly falls back to legacy control socket on disconnect/ENOENT.

### `sources/base-system/systemd/src/udev/udevadm-util.h`
- Purpose: Public header for shared `udevadm` utility functions.
- Important symbols/config: Prototypes for device lookup, action/resolve parsing, key-value parsing, daemon ping, rules search.
- Dependencies: `sd-device`, `udev-def`, `shared-forward` types (`ConfFile`, `usec_t`, etc.).
- Integration role: Contracts between verb implementations and shared helper logic.
- Risks: API is thin; behavior expectations live mostly in `.c`, so callers must handle nuanced return conventions.
- Study notes: Good entry point to map which verbs rely on which common helper paths.

### `sources/base-system/systemd/src/udev/udevadm-verify.c`
- Purpose: Implements `udevadm verify` to parse/check udev rules files and summarize pass/fail.
- Important symbols/config: `arg_resolve_name_timing`, `arg_root`, `arg_summary`, `arg_style`, `verify_rules_file()`, `verify_rules()`.
- Dependencies: rule parser (`udev_rules_parse_file(..., extra_checks=true)`), `search_rules_files()` helper, colored summary output.
- Integration role: Static validation path for rules QA/CI, including style-notice gating.
- Risks: Style notices can intentionally make command fail (nonzero) when `--no-style` is not used; correctness depends on root/path resolution and masking semantics in rules search.
- Study notes: Issue severity is interpreted via bitmask over log levels (`ERR`, `WARNING`, optional `NOTICE`).

### `sources/base-system/systemd/src/udev/udevadm-wait.c`
- Purpose: Implements `udevadm wait` to block until specified `/dev` or `/sys` paths are added/initialized/removed, optionally with queue-settle behavior.
- Important symbols/config: `WaitUntil` enum, `arg_wait_until`, `arg_settle`, `check_device()`, event sources (udev monitor, optional kernel monitor, inotify, timeout, periodic workaround timer).
- Dependencies: `sd_event`, `sd_device_monitor`, `udev_queue_is_empty()`, path safety helpers.
- Integration role: Synchronization primitive for scripts that need deterministic device readiness/removal.
- Risks: Matching logic mixes sysname/devname/devlinks and can miss edge cases; settle mode depends on queue observability; timeout defaults to infinity unless set.
- Study notes: Kernel monitor + periodic timer are specifically used to mitigate missing loop-device uevents when waiting for “added but not necessarily initialized.”

### `sources/base-system/systemd/src/udev/udevadm.c`
- Purpose: Top-level `udevadm` CLI entrypoint and verb dispatcher; also dispatches to `udevd` path when invoked as `udevd`.
- Important symbols/config: verb registrations (`VERB_SCOPE`), global options (`--debug`, `--help`, `--version`), `run()`, `print_version()`.
- Dependencies: generic verb/option/help framework, labeling/MAC init, udev config parsing, `run_udevd()` from daemon side.
- Integration role: Command router unifying all udev admin/test workflows in one binary.
- Risks: Behavior differs by invocation name (`udevadm` vs `udevd`), so packaging/symlink setup matters.
- Study notes: Performs `udev_parse_config()` and `log_setup()` before verb dispatch, so subcommands inherit configured logging context.

### `sources/base-system/systemd/src/udev/udevadm.h`
- Purpose: Shared declarations for all `udevadm` verb entrypoints and `print_version()`.
- Important symbols/config: `verb_*_main()` prototypes for each subcommand.
- Dependencies: forward declarations via `shared-forward.h`.
- Integration role: Central interface boundary used by dispatcher and per-verb compilation units.
- Risks: Prototype drift would break dispatch linkage at build time.
- Study notes: Useful checklist for all supported verbs in this source set.

### `sources/base-system/systemd/src/udev/udevd.c`
- Purpose: Implements daemon startup path `run_udevd()`.
- Important symbols/config: `manager_new/load/main`, root check (`must_be_root`), `umask(022)`, `mac_init()`, `rlimit_nofile_bump`, `/run/udev` creation, optional daemonization (`arg_daemonize`).
- Dependencies: udev manager subsystem, logging, labeling/MAC, dynamic module preload (`acl`, `blkid`, `kmod`, `mount`, `tpm2`), terminal/process utilities.
- Integration role: Core service bootstrap for systemd-udevd runtime.
- Risks: Daemonization/fork path must preserve expected stdio/log semantics; startup hard-fails on privilege or `/run/udev` issues.
- Study notes: Preloading shared libs before worker forking reduces per-worker latency/faults.

### `sources/base-system/systemd/src/udev/udevd.h`
- Purpose: Header exposing daemon entrypoint.
- Important symbols/config: `int run_udevd(int argc, char *argv[]);`
- Dependencies: none beyond C declarations.
- Integration role: Connects `udevadm.c` invocation-name switch to daemon startup implementation.
- Risks: Minimal surface; mostly linkage contract.
- Study notes: Keeps daemon entrypoint intentionally narrow.

