# Research: sources/base-system/systemd/src/analyze/analyze-syscall-filter.c

Source group: `group-008576-37377679ab26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/analyze/analyze-syscall-filter.c`
- **Purpose:** Implements `systemd-analyze syscall-filter`; prints syscall groups, optionally specific group(s), and compares built-in sets with kernel-exposed syscall trace events.
- **Important symbols/config:** `verb_syscall_filters()`, `load_kernel_syscalls()`, `syscall_set_add/remove()`, `dump_syscall_filter()`, `HAVE_SECCOMP`, `arg_quiet`, `arg_pager_flags`.
- **Dependencies:** `seccomp-util.h` (`SyscallFilterSet`, `syscall_filter_sets`, `syscall_filter_set_find`), `set.h`, `strv.h`, tracefs/debugfs files, logging/pager helpers.
- **Integration role:** Backend for the `syscall-filter` verb registered in `analyze.c`; bridges compile-time syscall group definitions with runtime kernel availability.
- **Risks/study notes:** Runtime kernel list is heuristic (trace events, not direct syscall table); access may fail under permissions/mount constraints; historical syscall renames are manually filtered; output semantics differ in `--quiet`.

## `sources/base-system/systemd/src/analyze/analyze-syscall-filter.h`
- **Purpose:** Declares syscall-filter verb entrypoint.
- **Important symbols/config:** `int verb_syscall_filters(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Included by `analyze.c` verb registry.
- **Risks/study notes:** Minimal surface; behavior gated in `.c` by `HAVE_SECCOMP`.

## `sources/base-system/systemd/src/analyze/analyze-time-data.c`
- **Purpose:** Collects and normalizes boot/unit timing data from `org.freedesktop.systemd1` over D-Bus; formats startup summary text.
- **Important symbols/config:** `acquire_boot_times()`, `pretty_boot_time()`, `acquire_time_data()`, `subtract_timestamp()`, static `BootTimes times` cache, `arg_runtime_scope`, soft-reboot handling (`soft_reboots_count`, `reverse_offset`).
- **Dependencies:** `sd-bus`, bus property mapping helpers, unit parsing helpers (`bus_parse_unit_info`), `special.h` (`default.target`), `time-util.h`, `strv`.
- **Integration role:** Shared data layer used by `verb_time` and likely other timing verbs (`plot`, `blame`, `critical-chain` paths in adjacent files).
- **Risks/study notes:** Static cache can stale across scope/context changes within one process; assertions assume monotonic relationships; soft-reboot offset logic is complex and critical for avoiding misleading large graphs.

## `sources/base-system/systemd/src/analyze/analyze-time-data.h`
- **Purpose:** Defines timing data structures and exports acquisition/cleanup APIs.
- **Important symbols/config:** `BootTimes`, `UnitTimes`, `acquire_boot_times()`, `pretty_boot_time()`, `acquire_time_data()`, cleanup helpers.
- **Dependencies:** `shared-forward.h`, `unit-def.h` (dependency dimensions).
- **Integration role:** Contract between timing data providers and timing visualization/reporting verbs.
- **Risks/study notes:** `reverse_offset` semantics are central; consumers must apply it consistently to per-unit timestamps.

## `sources/base-system/systemd/src/analyze/analyze-time.c`
- **Purpose:** Implements `systemd-analyze time` command.
- **Important symbols/config:** `verb_time()`, `acquire_bus()`, `pretty_boot_time()`.
- **Dependencies:** Bus connection utility and time-data module.
- **Integration role:** Thin CLI wrapper around timing summary generation.
- **Risks/study notes:** Fails hard on bus/connect errors; no fallback offline path.

## `sources/base-system/systemd/src/analyze/analyze-time.h`
- **Purpose:** Declares `verb_time`.
- **Important symbols/config:** `int verb_time(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Used by `analyze.c` verb table.
- **Risks/study notes:** None beyond declaration consistency.

## `sources/base-system/systemd/src/analyze/analyze-timespan.c`
- **Purpose:** Implements `systemd-analyze timespan`; parses durations and prints normalized microseconds + human form table.
- **Important symbols/config:** `verb_timespan()`, `parse_time(..., USEC_PER_SEC)`, `time_parsing_hint(...)`, table formatting with glyph microsecond label.
- **Dependencies:** `format-table`, `time-util`, `glyph-util`, logging.
- **Integration role:** Expression-evaluation utility verb.
- **Risks/study notes:** Returns on first parse failure; helpful cross-hints to related commands reduce user error.

## `sources/base-system/systemd/src/analyze/analyze-timespan.h`
- **Purpose:** Declares `verb_timespan`.
- **Important symbols/config:** `int verb_timespan(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Verb registration include.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze-timestamp.c`
- **Purpose:** Implements `systemd-analyze timestamp`; parses timestamps and renders normalized/local/UTC/Unix/relative views.
- **Important symbols/config:** `test_timestamp_one()`, `verb_timestamp()`, `parse_timestamp()`, `in_utc_timezone()`, `TABLE_TIMESTAMP[_UTC|_RELATIVE]`.
- **Dependencies:** `time-util`, `format-table`, logging utilities.
- **Integration role:** Clock/time validation verb complementing `timespan` and `calendar`.
- **Risks/study notes:** Mixed-success handling via `RET_GATHER` means later args still run; parse hints intentionally point to timespan when input fits duration syntax.

## `sources/base-system/systemd/src/analyze/analyze-timestamp.h`
- **Purpose:** Declares `verb_timestamp`.
- **Important symbols/config:** `int verb_timestamp(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Verb wiring.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze-unit-files.c`
- **Purpose:** Implements `systemd-analyze unit-files`; lists unit ID symlink mappings and aliases, optional fnmatch filtering.
- **Important symbols/config:** `verb_unit_files()`, `strv_fnmatch_strv_or_empty()`, `lookup_paths_init_or_warn()`, `unit_file_build_name_map()`.
- **Dependencies:** `path-lookup`, `unit-file`, `hashmap`, `fnmatch`.
- **Integration role:** Configuration/search-path inspection verb.
- **Risks/study notes:** Output depends on runtime scope and discovered lookup paths; pattern matching is against both key and target(s).

## `sources/base-system/systemd/src/analyze/analyze-unit-files.h`
- **Purpose:** Declares `verb_unit_files`.
- **Important symbols/config:** `int verb_unit_files(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Verb export.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze-unit-gdb.c`
- **Purpose:** Implements `systemd-analyze unit-gdb`; attaches `gdb`/`lldb` to a service `MainPID`.
- **Important symbols/config:** `verb_unit_gdb()`, `unit_name_mangle_with_suffix()`, D-Bus `MainPID` query, `arg_debugger`, `arg_debugger_args`, `arg_root` sysroot injection, `pidref_safe_fork()`.
- **Dependencies:** D-Bus/systemd manager interfaces, process/signal helpers, runtime scope globals.
- **Integration role:** Advanced unit/service troubleshooting verb.
- **Risks/study notes:** Local transport only; requires active `MainPID`; debugger command is constrained to `gdb|lldb`; signal behavior intentionally altered to avoid debugger interference.

## `sources/base-system/systemd/src/analyze/analyze-unit-gdb.h`
- **Purpose:** Declares `verb_unit_gdb`.
- **Important symbols/config:** `int verb_unit_gdb(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Verb linkage.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze-unit-paths.c`
- **Purpose:** Implements `systemd-analyze unit-paths`; prints effective unit search directories.
- **Important symbols/config:** `verb_unit_paths()`, `lookup_paths_init_or_warn()`, iteration over `paths.search_path`.
- **Dependencies:** `path-lookup`, `strv`, global runtime scope.
- **Integration role:** Scope-aware inspection utility (system/user/global).
- **Risks/study notes:** Behavior is scope-dependent; used in `analyze.c` with explicit `--global` constraints.

## `sources/base-system/systemd/src/analyze/analyze-unit-paths.h`
- **Purpose:** Declares `verb_unit_paths`.
- **Important symbols/config:** `int verb_unit_paths(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Verb export.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze-unit-shell.c`
- **Purpose:** Implements `systemd-analyze unit-shell`; enters target service namespaces and runs shell/command.
- **Important symbols/config:** `verb_unit_shell()`, D-Bus `MainPID` lookup, `namespace_open()`, `namespace_fork()`, shell fallback chain (`DEFAULT_USER_SHELL`, `/bin/bash`, `/bin/sh`).
- **Dependencies:** namespace/process helpers, D-Bus utilities, unit-name mangling.
- **Integration role:** Interactive runtime introspection/debugging verb.
- **Risks/study notes:** Local transport only; depends on namespace access privileges; command parsing is special-cased in top-level arg parser to preserve command args.

## `sources/base-system/systemd/src/analyze/analyze-unit-shell.h`
- **Purpose:** Declares `verb_unit_shell`.
- **Important symbols/config:** `int verb_unit_shell(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Verb registration include.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze-verify-util.c`
- **Purpose:** Core verification engine for unit files: path preparation, manager test-run setup, executable/doc checks, syntax-warning policy.
- **Important symbols/config:** `verify_prepare_filename()`, `verify_set_unit_path()`, `verify_executable()`, `verify_units()`, `RecursiveErrors` handling, syntax callback via `set_log_syntax_callback`.
- **Dependencies:** manager internals (`manager_new/startup/add_job`), unit loading APIs, path/unit-name helpers, environment (`SYSTEMD_UNIT_PATH`), command executable lookup.
- **Integration role:** Shared backend for `verb_verify` and test target extraction.
- **Risks/study notes:** Complex return semantics (`RET_GATHER`, warning-set + recursive mode -> `-ENOTRECOVERABLE`); environment mutation (`SYSTEMD_UNIT_PATH`) affects lookup behavior; callback uses `POINTER_MAX` sentinel on OOM.

## `sources/base-system/systemd/src/analyze/analyze-verify-util.h`
- **Purpose:** Declares verification APIs and recursive error mode enum.
- **Important symbols/config:** `RecursiveErrors` (`yes/no/one`), `verify_units()`, `verify_executable()`, string-table lookup declarations.
- **Dependencies:** forward declarations for `Unit`, `ExecCommand`, runtime scope types.
- **Integration role:** Public interface for verify command and tests.
- **Risks/study notes:** Exit-status policy depends on caller interpreting negative errno returns.

## `sources/base-system/systemd/src/analyze/analyze-verify.c`
- **Purpose:** CLI wrapper for `systemd-analyze verify`; supports alias syntax preprocessing and temporary workspace setup.
- **Important symbols/config:** `process_aliases()` (`src:aliasname` style via `extract_first_word`), `mkdtemp_malloc`, `copy_file`, `verb_verify()`.
- **Dependencies:** verify-util backend, tmpdir/rm helpers, path extraction/copy utilities.
- **Integration role:** Front-end command handler that normalizes file inputs then delegates to `verify_units`.
- **Risks/study notes:** Alias parsing relies on `:` splitting with escaping rules; tempdir lifecycle is automatic cleanup but failures abort whole run.

## `sources/base-system/systemd/src/analyze/analyze-verify.h`
- **Purpose:** Declares `verb_verify`.
- **Important symbols/config:** `int verb_verify(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Included by main verb registry.
- **Risks/study notes:** Minimal.

## `sources/base-system/systemd/src/analyze/analyze.c`
- **Purpose:** Main `systemd-analyze` entrypoint: global option state, option parsing, verb registration/help, image mounting flow, dispatch.
- **Important symbols/config:** global `arg_*` variables; `acquire_bus()`, `bus_get_unit_property_strv()`, `time_parsing_hint()`, `parse_argv()`, `run()`, extensive `VERB_SCOPE` registrations and option compatibility checks.
- **Dependencies:** broad shared/core systemd infra: bus, parser, image dissection/mount, verb framework, table/help utilities.
- **Integration role:** Central orchestrator for all analyze subcommands in this directory.
- **Risks/study notes:** Many cross-option constraints; `unit-shell` parsing mode is special; root/image mutual exclusion is enforced here; command surface changes require syncing shell completions.

## `sources/base-system/systemd/src/analyze/analyze.h`
- **Purpose:** Shared globals/types/prototypes used across analyze subcommands.
- **Important symbols/config:** `DotMode`, `CapabilityMode`, `extern arg_*` declarations, `acquire_bus()`, `bus_get_unit_property_strv()`, `time_parsing_hint()`.
- **Dependencies:** `shared-forward.h` and externally defined enums/types.
- **Integration role:** Common contract binding all verb implementations to top-level argument state.
- **Risks/study notes:** Heavy reliance on global mutable state; tests may override selected globals (e.g., `arg_instance`).

## `sources/base-system/systemd/src/analyze/meson.build`
- **Purpose:** Build definition for `systemd-analyze` executable and verify test.
- **Important symbols/config:** `systemd_analyze_sources`, `systemd_analyze_extract_sources` (`analyze-verify-util.c`), executable template fields (`public/install` gated by `ENABLE_ANALYZE`), `libseccomp_cflags` dependency.
- **Dependencies:** `libcore`, `libshared`, Meson templates/macros from parent build.
- **Integration role:** Controls compilation/linking and test object reuse.
- **Risks/study notes:** Split extract source indicates reuse in tests; source list must stay in sync with new verbs/modules.

## `sources/base-system/systemd/src/analyze/test-verify.c`
- **Purpose:** Unit test for `verify_executable()` behavior.
- **Important symbols/config:** `TEST(verify_nonexistent)`, local `arg_instance` override, assertions for ignore-failure flag and existing/non-existing binaries.
- **Dependencies:** `analyze-verify-util.h`, `execute.h` (`ExecCommand` flags), test framework macros.
- **Integration role:** Regression coverage for executable validation logic in verify backend.
- **Risks/study notes:** Narrow scope test only; no coverage for recursive-errors, path setup, or manager startup behavior.

