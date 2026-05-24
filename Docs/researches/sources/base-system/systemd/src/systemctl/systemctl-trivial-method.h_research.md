# Research: sources/base-system/systemd/src/systemctl/systemctl-trivial-method.h

Source group: `group-008843-f94eb757379d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-show.c`
- **Purpose:** Implements `systemctl show`, `systemctl status`, and `systemctl help` data retrieval/formatting for units and manager state.
- **Important symbols/config:** `UnitStatusInfo`, `ExecStatusInfo`, `UnitCondition`, `QuotaInfo`; `SystemctlShowMode`; `show_one()`, `show_all()`, `show_system_status()`, `verb_show()`, `print_status_info()`, `print_property()`.
- **Dependencies:** Heavy use of `sd-bus` property mapping (`bus_map_all_properties`, `bus_message_print_all_properties`), journal display, cgroup/process display, timestamp/format helpers, unit-name/path helpers.
- **Integration role:** Core read-path for runtime inspection in `systemctl`; consumes global CLI flags (`arg_*`) for output shape (`--all`, `--full`, `--quiet`, `--property`, `--timestamp`, `--with-dependencies`, etc.).
- **Risks:** Very large polymorphic property printer with many D-Bus signatures; parser/format mismatch risk when manager-side signatures evolve. Status output mutates some fields while printing (e.g., PID de-dup logic), so reuse of struct after print is unsafe by design.
- **Study notes:** Key architecture is “map properties into structs for pretty status, or rewind raw bus message for low-level key/value printing.” `Exec*Ex` handling adds flag-string conversion and duplicate suppression.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-show.h`
- **Purpose:** Public declaration for show/status/help verb handler.
- **Important symbols/config:** `int verb_show(int argc, char *argv[], uintptr_t _data, void *userdata);`
- **Dependencies:** `shared-forward.h` for shared type forward declarations.
- **Integration role:** Included by verb registration/dispatch units.
- **Risks:** Minimal; interface stability matters because dispatch table references this symbol.
- **Study notes:** Thin header, no local config.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-start-special.c`
- **Purpose:** Handles special lifecycle actions (`halt`, `poweroff`, `reboot`, `kexec`, `exit`, sleep-family) with logind + direct-manager fallback logic.
- **Important symbols/config:** `load_kexec_kernel()`, `set_exit_code()`, `verb_start_special()`, `verb_start_system_special()`.
- **Dependencies:** Boot Loader Spec parsing (`bootspec`), EFI helpers, reboot utilities, logind interface, `verb_start()`, `verb_trivial_method()`, direct halt path (`halt_now()`).
- **Integration role:** Bridges high-level special verbs to either logind mediation, direct manager D-Bus calls, or forced immediate kernel-level actions (`--force --force`).
- **Risks:** Kexec path has multiple fallbacks (existing kernel, file syscall, decompression/extraction, external `kexec` binary); behavior depends on architecture/kernel support and can fail late. Safety/authorization behavior differs by `arg_force`.
- **Study notes:** Distinguishes termination actions from sleep actions; for termination, also prepares firmware/boot-loader next-boot settings and reboot arguments.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-start-special.h`
- **Purpose:** Exposes special-action entry points.
- **Important symbols/config:** `verb_start_special()`, `verb_start_system_special()`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Used by command verb table.
- **Risks:** None beyond ABI/symbol consistency.
- **Study notes:** `verb_start_system_special()` is the scope-checking wrapper for system-only actions.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-start-unit.c`
- **Purpose:** Implements unit job submission for verbs like `start/stop/restart/reload/isolate/enqueue-marked`.
- **Important symbols/config:** `unit_actions[]`, `verb_to_method()`, `verb_to_job_type()`, `start_unit_one()`, `enqueue_marked_jobs()`, `action_table[]`, `verb_to_action()`, `verb_start()`.
- **Dependencies:** D-Bus manager methods (`StartUnit`, `EnqueueUnitJob`, `EnqueueMarkedJobs`), job/unit wait contexts, name expansion, dependency warnings, polkit/password agents.
- **Integration role:** Main execution path for activation/deactivation jobs and special target-based actions; returns translated exit statuses and supports transaction display/wait modes.
- **Risks:** Behavior matrix is flag-heavy (`--wait`, `--no-block`, `--show-transaction`, `--marked`, `--verbose`), so regression risk is in option interactions and fallback paths.
- **Study notes:** Uses newer `EnqueueUnitJob()` only when needed and falls back cleanly if manager lacks method; tracks stopped units to warn about still-active triggering units.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-start-unit.h`
- **Purpose:** Declares start-unit verb API and shared action metadata.
- **Important symbols/config:** `verb_start()`, `struct action_metadata`, `action_table`, `verb_to_action()`.
- **Dependencies:** `systemctl.h` for `enum action`.
- **Integration role:** Shared contract between special-action logic and generic start path.
- **Risks:** Table/enum alignment must stay synchronized.
- **Study notes:** Header exposes both dispatch entry and action mapping utilities.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-switch-root.c`
- **Purpose:** Implements `systemctl switch-root` (initrd-only root pivot request via PID1 D-Bus).
- **Important symbols/config:** `same_file_in_root()`, `verb_switch_root()`.
- **Dependencies:** initrd detection, path validation/chase, `/proc/cmdline` parsing for `init=`, signal disposition helpers, `SwitchRoot` manager method.
- **Integration role:** Safety-checked client path for transitioning from initrd to real rootfs.
- **Risks:** Strict local/initrd-only gating; incorrect root/init paths or remote transport cause hard failure. Temporarily mutates `saved_argv[0][0]` to avoid PID1 kill sweep side effects.
- **Study notes:** Explicitly ignores `SIGTERM` during transition to avoid false failure status if new PID1 signals lingering old process.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-switch-root.h`
- **Purpose:** Declaration for switch-root verb.
- **Important symbols/config:** `verb_switch_root(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Used by verb registration.
- **Risks:** None significant.
- **Study notes:** Thin interface-only header.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-trivial-method.c`
- **Purpose:** Generic handler for verbs that map to a single manager method call without extra logic.
- **Important symbols/config:** `verb_trivial_method()`, method selection chain (`ClearJobs`, `ResetFailed`, `Halt`, `Reboot`, etc.).
- **Dependencies:** D-Bus manager call helpers, polkit opening, global `arg_action` for legacy fallback logging behavior.
- **Integration role:** Compatibility/deprecated and simple control verbs reuse this to avoid duplicated boilerplate.
- **Risks:** Method mapping is string-based; adding/changing verbs requires careful mapping updates.
- **Study notes:** Suppresses hard logging for legacy-command mode to permit higher-level fallback behavior.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-trivial-method.h`
- **Purpose:** Declares trivial-method verb function.
- **Important symbols/config:** `verb_trivial_method(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Imported where verb dispatch table references trivial method handler.
- **Risks:** Minimal.
- **Study notes:** No extra types/config.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-util.c`
- **Purpose:** Shared utility layer for bus acquisition, unit lookup/list/filter, dependency expansion, unit-file path discovery, warnings, and emergency reboot helpers.
- **Important symbols/config:** `acquire_bus_full()`, `translate_bus_error_to_exit_status()`, `get_unit_list()`, `expand_unit_names()`, `unit_find_paths()`, `lookup_unit_by_pidref()`, `output_show_unit()`, `install_client_side()`, `halt_now()`.
- **Dependencies:** `sd-bus`, install/unit-file libs, path lookup/chase, pidref/pidfd, table output, reboot utilities, many `arg_*` globals.
- **Integration role:** Central shared backend used by multiple verbs (`show`, `start`, `enable`, `whoami`, etc.); encapsulates manager API compatibility fallbacks.
- **Risks:** Many conditional branches for transport/scope/offline/chroot/template cases; incorrect branch choice can change behavior significantly (manager-side vs client-side install/unit resolution).
- **Study notes:** Notable compatibility patterns: `ListUnitsByPatterns`→`ListUnitsFiltered` fallback and `GetUnitByPIDFD`→`GetUnitByPID` fallback with pidref verification.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-util.h`
- **Purpose:** Public utility declarations and shared enums/constants for systemctl internals.
- **Important symbols/config:** LSB-like status exit codes (`EXIT_PROGRAM_*`), `BusFocus`, `InstallClientSide`, utility function declarations.
- **Dependencies:** `systemctl.h` plus shared types (`LookupPaths`, `UnitInfo`, `Table`, `UnitFileState`, etc.).
- **Integration role:** Cross-module API surface for command handlers.
- **Risks:** Broad header; signature drift impacts many files.
- **Study notes:** Exit code constants here are specifically for status-like semantics, separate from generic process exit-status enums.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-whoami.c`
- **Purpose:** Implements `systemctl whoami` (map caller PID(s) to owning unit).
- **Important symbols/config:** `verb_whoami()`.
- **Dependencies:** `acquire_bus(BUS_FULL)`, `get_unit_by_pid()`, `lookup_unit_by_pidref()`, PID parsing.
- **Integration role:** Small diagnostic verb built on shared PID→unit resolution utilities.
- **Risks:** Refuses implicit local-PID lookup on remote transport; per-PID failures are aggregated, so mixed success/failure output is possible.
- **Study notes:** Uses non-pidfd path for own PID (`0`) because process cannot disappear during self-query.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-whoami.h`
- **Purpose:** Declaration for whoami verb.
- **Important symbols/config:** `verb_whoami(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Included by verb-dispatch compilation units.
- **Risks:** None meaningful.
- **Study notes:** Interface-only.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl.c`
- **Purpose:** Main CLI front-end: global argument state, option parsing, help output, verb registration, and command dispatch.
- **Important symbols/config:** Many global `arg_*` variables; `systemctl_parse_argv()`, `systemctl_dispatch_parse_argv()`, `systemctl_main()`, `VERB_SCOPE(...)` tables.
- **Dependencies:** option parser framework, help/table formatting, transport/scope parsing, type/state parsers, legacy command parsers (`halt`, `shutdown`), verb framework.
- **Integration role:** Orchestrator that converts CLI into normalized global config + verb call; enforces global validation constraints (`--wait` vs `--no-block`, transport/scope validity, `--marked` rules, `--root` with online-only verbs).
- **Risks:** Large mutable global option state; cross-option interactions are dense and easy to regress. Verb table is the behavioral contract for CLI UX and compatibility aliases.
- **Study notes:** Dispatch mode depends on executable invocation name (`halt`, `poweroff`, etc.) to preserve legacy command semantics.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl.h`
- **Purpose:** Core shared definitions for systemctl internals.
- **Important symbols/config:** `enum action`, `enum dependency`, declarations of all global `arg_*` options, `arg_job_mode()` helper, parse/dispatch entry points.
- **Dependencies:** shared forward types and enums (`RuntimeScope`, `BusTransport`, `OutputMode`, etc.).
- **Integration role:** Central contract tying parser, verb implementations, and utility code through common runtime state.
- **Risks:** Global-state coupling; changes here ripple through most of systemctl.
- **Study notes:** `arg_job_mode()` defaulting to `"replace"` is a key implicit behavior when user does not specify job mode.

