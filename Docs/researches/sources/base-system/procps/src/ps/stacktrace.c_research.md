# Research: sources/base-system/procps/src/ps/stacktrace.c

Source group: `group-004389-5116c26f3858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/src/ps/sortformat.c`

- Purpose:
  - Central parser/normalizer for `ps` output format and sort options (`-o/-O/o/O/--format/--sort` and related flags/modifiers).
  - Defers raw option strings, then resolves them into linked lists of `format_node` and `sort_node` used later by rendering/sorting.

- Important symbols/configuration:
  - Global parser state: `sf_list`, `have_gnu_sort`, `already_parsed_sort`, `already_parsed_format`.
  - Core parsers:
    - `do_one_spec()` resolves a single format token or macro to one/many `format_node`.
    - `format_parse()` parses delimiter-separated format lists, header overrides (`=`), width overrides (`:`), with AIX fallback via `aix_format_parse()`.
    - `do_one_sort_spec()`, `long_sort_parse()`, `verify_short_sort()`, `short_sort_parse()` handle sort syntax.
    - `parse_O_option()` disambiguates overloaded BSD `O` (sort vs format) and applies ordering constraints.
  - Deferred pipeline:
    - `defer_sf_option()` stores raw option text with source code (`sf_code`) for later parse.
    - `process_sf_options()` performs full parse, merges cooked nodes into global `format_list`/`sort_list`, applies env/defaults/modifiers.
  - Default-output construction:
    - `generate_sysv_list()` builds implicit SysV-like column sets from `format_flags`, `format_modifiers`, `thread_flags`, `personality`.
    - Post-processing helpers: `fmt_add_after()`, `fmt_delete()`, `O_wrap()`.

- Dependencies:
  - Internal lookup/metadata: `search_format_array`, `search_macro_array`, `search_aix_array`, `search_shortsort_array`.
  - Global config/state from `common.h`: `format_list`, `sort_list`, `format_flags`, `format_modifiers`, `thread_flags`, `personality`, `forest_type`, default spec strings (`sysv_*`, `bsd_*`).
  - Utility/memory/error: `xmalloc`, `xstrdup`, `catastrophic_failure`, `_()` i18n, `procps_pid_length()`.
  - libc/env: `getenv`, string/stdio/stdlib.

- Integration role:
  - Sits between CLI/personality parsing and final table/sort execution.
  - Produces canonical linked-list specs that downstream `ps` formatting and sorting code consumes.
  - Enforces conflict rules among format/sort options, thread modes, modifiers, and environment override (`PS_FORMAT`).

- Risks / edge cases:
  - Global mutable parser state makes ordering-sensitive behavior and reentrancy/thread-safety poor.
  - Intentional memory leaks (`reset_sortformat` only nulls pointers) are acceptable for short-lived process but complicate embedding/tests.
  - Multiple ambiguous paths around BSD `O` and Unix98 compatibility can cause subtle regressions.
  - Recursion (`parse_O_option`) and repeated list reversal/merge logic are easy to break if node ordering assumptions change.
  - Uses `atoi` and many manual tokenization paths; validation exists but remains brittle.
  - Explicit FIXME/TODO comments indicate known semantic issues (column ordering bugs, width rules, thread/sort semantics).

- Study notes:
  - Read in this order: `defer_sf_option` -> `parse_O_option` -> `format_parse`/`long_sort_parse` -> `process_sf_options`.
  - Track list direction carefully: many builders prepend, then later reverse during merge.
  - Build a matrix of option combinations (`-o`, `-O`, `O`, `--sort`, `-L/-T`, modifiers like `-y/-c/-j`) to validate conflict logic.
  - Pay special attention to personality-specific branches (`PER_*`) and their header-name assumptions in `fmt_add_after`/`fmt_delete`.

## `sources/base-system/procps/src/ps/stacktrace.c`

- Purpose:
  - Debug-only helper to trigger GDB against the running `ps` process and print backtrace lines.
  - Provides optional SIGSEGV hook (under `#ifdef DEBUG`) to auto-run stack trace.

- Important symbols/configuration:
  - Modes: `INTERACTIVE` and `STACK_TRACE`.
  - `debug(method, prog_name)` forks child debugger flow and then spins (`while(x);`) in parent.
  - `stack_trace()`:
    - forks `gdb <prog_name> <pid>`,
    - drives it via pipes (`backtrace`, probe command, `quit`),
    - reads output and prints only lines beginning with `#` (stack frames).
  - Signal handlers:
    - `stack_trace_sigchld()` sets `stack_trace_done`.
    - `stack_trace_sigsegv()` (DEBUG build only) invokes `debug(STACK_TRACE, stored_prog_name)`.
  - `stored_prog_name` default sentinel if not initialized.

- Dependencies:
  - POSIX process/IPC primitives: `fork`, `execvp`, `pipe`, `dup`, `select`, `read`, `write`, `close`, `signal`.
  - Wait headers included but explicit wait logic not used in current flow.
  - Requires external `gdb` available in `PATH`.

- Integration role:
  - Not core `ps` functionality; diagnostic path for developers.
  - `init_stack_trace()` can be called during startup (DEBUG builds) to attach SIGSEGV behavior.

- Risks / edge cases:
  - Parent infinite busy-wait (`while(x);`) in `debug()` is effectively a hard hang unless externally interrupted.
  - Signal handling uses legacy `signal()` and global flag; no robust child reaping/error propagation.
  - Pipe/select loop reads one byte at a time and does minimal parsing; potential truncation/format sensitivity.
  - Calling heavy debugger logic from SIGSEGV handler context is unsafe/non-async-signal-safe.
  - `_exit(0)` used on many error paths hides failure status.
  - Hard dependency on `gdb`; behavior degrades silently if unavailable.

- Study notes:
  - Treat this as legacy debugging scaffolding, not production-safe crash handling.
  - If modernizing, prioritize replacing busy-wait with proper synchronization (`waitpid`/timeouts), safer signal strategy (`sigaction`), and explicit error reporting.
  - Verify where/if `init_stack_trace()` is called in DEBUG builds to understand actual runtime reachability.

