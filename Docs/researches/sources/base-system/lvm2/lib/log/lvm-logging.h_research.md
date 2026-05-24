# Research: sources/base-system/lvm2/lib/log/lvm-logging.h

Source group: `group-003815-f8b33910dc86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/log/log.c`

- **Purpose**: Core runtime logging engine for LVM2. Routes messages to stdout/stderr, debug file, syslog, optional systemd journal, optional external callback, and report subsystem; also tracks/stores first error code/message state.
- **Important symbols/configuration**:
  - Global sinks/state: `_log_stream` (custom out/err/report streams), `_log_file`, `_syslog`, `_log_journal`, `_log_suppress`, `_indent`, `_msg_prefix`.
  - Error capture: `_lvm_errno`, `_store_errmsg`, `_lvm_errmsg` buffer (`MAX_ERRMSG_LEN` 512KB).
  - Report bridge: `_log_report` + `log_set_report_*` / `log_get_report_state`.
  - Formatting controls: `_debug_file_fields`, `_debug_output_fields`, `log_level/log_stderr/log_once/log_bypass_report` flag handling.
  - Environment knobs: `LVM_LOG_FILE_EPOCH`, `LVM_LOG_FILE_MAX_LINES`, `LVM_EXPECTED_EXIT_STATUS`, `LVM_SUPPRESS_SYSLOG`, `DM_ABORT_ON_INTERNAL_ERRORS`.
- **Dependencies**:
  - Internal: report API (`report_cmdlog`), command/debug context helpers (`verbose_level`, `debug_level`, `debug_class_is_logged`, `log_command_file`, `log_command_info`), memlock critical-section check, dm hash/string helpers.
  - External libc/sys: `fdopen`, `setvbuf`, `syslog/vsyslog`, `/proc/self/stat` parsing, optionally `sd_journal_printv/sd_journal_send`.
- **Integration role**:
  - `print_log`/`print_log_libdm` are the central entry points used by macros from headers.
  - Supports custom FDs for CLI/daemon embedding (`init_custom_log_streams`), and callback-based integration (`init_log_fn`).
  - Report-mode logging is conditionally preferred for command status contexts and can be bypassed via level flags.
- **Risks / edge cases**:
  - Process-global mutable state; no visible locking in this file (likely non-thread-safe behavior if used concurrently).
  - `stored_errmsg_with_clear()` returns `const char *` from `strdup`; ownership/lifetime can be misused by callers.
  - `_log_suppress` is checked for visible output path; file/syslog/journal suppression semantics depend on other code paths.
  - `LVM_LOG_FILE_MAX_LINES` triggers forced abort path (`fatal_internal_error`) once limit is hit.
  - Reopen/FD stream manipulation must avoid invalid modes; error handling exists but stream replacement is delicate.
- **Study notes**:
  - `_vprint_log()` is the key control-flow hub; read it top-to-bottom once for severity routing and once for sink routing.
  - Track how `_LOG_ONCE` + `_duplicated` hash downgrades repeated errors to notice.
  - Journal behavior is flag-based (`COMMAND`, `OUTPUT`, `DEBUG`) and independent from normal console visibility logic.

## `sources/base-system/lvm2/lib/log/log.h`

- **Purpose**: Public macro layer for log levels, log classes, convenience aliases, and syscall-style error logging.
- **Important symbols/configuration**:
  - Severity/flags: `_LOG_FATAL.._LOG_DEBUG`, `_LOG_STDERR`, `_LOG_ONCE`, `_LOG_BYPASS_REPORT`.
  - Extractors: `log_level(x)`, `log_stderr(x)`, `log_once(x)`, `log_bypass_report(x)`.
  - Debug field and journal bit constants: `LOG_DEBUG_FIELD_*`, `LOG_JOURNAL_*`.
  - Debug classes: `LOG_CLASS_MEM/DEVS/.../IO` used by classed debug macros.
  - Macro API: `log_error`, `log_warn`, `log_print`, `log_debug_*`, `log_sys_error`, `stack`, `return_0`/`goto_out` helpers.
- **Dependencies**:
  - Relies on `LOG_LINE*` macros defined in `lvm-logging.h` before including this header.
  - Uses `errno`/`strerror` from libc for syscall wrappers.
- **Integration role**:
  - This is what most code calls; it standardizes metadata capture (`__FILE__`, `__LINE__`) and error/class tagging.
  - Encodes policy distinctions (e.g., visible `log_print` as warn-level output, warnings forced to stderr).
- **Risks / edge cases**:
  - Macro-heavy API can obscure control flow and side effects in callers.
  - `LOG_DEBUG_FIELD_ALL` being `0` is intentional (interpreted as “no filter”), easy to misread.
  - Helper macros like `return_0` inject debug logging (`stack`) on every use, affecting verbosity/perf.
- **Study notes**:
  - Understand that “warn” doubles as user-visible output level in this subsystem.
  - Review `_LOG_ONCE` behavior together with `log.c` duplicate hash to see actual runtime effect.

## `sources/base-system/lvm2/lib/log/lvm-logging.h`

- **Purpose**: Logging interface header wiring call-site macros to function implementations and exposing lifecycle/config/report APIs.
- **Important symbols/configuration**:
  - Entry points: `print_log`, `print_log_libdm`.
  - Macro bridge: `LOG_LINE`, `LOG_LINE_WITH_ERRNO`, `LOG_LINE_WITH_CLASS`.
  - Init/teardown/config: `init_log_file`, `init_syslog`, `init_log_journal`, `init_debug_*`, `fin_log`, `fin_syslog`.
  - Error-state API: `reset_lvm_errno`, `stored_errno`, `stored_errmsg`.
  - Report state model: `log_report_t`, context/object enums, setters/getters.
- **Dependencies**:
  - Includes `lib/misc/lvm-file.h` for custom FD structures, then `lib/log/log.h` for macro surface.
  - Forward-declares `dm_report` and `id` to avoid heavy includes.
- **Integration role**:
  - Canonical include for users of logging subsystem; provides both low-level function API and high-level macros.
  - Enables consistent report-context propagation across command processing layers.
- **Risks / edge cases**:
  - Header declares `syslog_suppress(int)` but implementation is not present in the provided `log.c` excerpt (must exist elsewhere or could drift).
  - Public API exposes many global-state mutators; ordering of init/reset calls matters.
- **Study notes**:
  - Read this header first to map callable surface, then `log.h` for macro semantics, then `log.c` for actual routing behavior.

