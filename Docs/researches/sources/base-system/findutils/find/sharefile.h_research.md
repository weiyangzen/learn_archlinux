# Research: sources/base-system/findutils/find/sharefile.h

Source group: `group-002079-10634542b711`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/findutils/find/pred.c`
- **Purpose:** Runtime predicate engine for `find`; implements most tests/actions and boolean operators used by expression tree evaluation.
- **Important symbols/config:** `pred_*` functions (e.g., `pred_and`, `pred_or`, `pred_delete`, `pred_type`, `pred_fprintf` bridge), `pred_timewindow`, `compare_num`, `match_lname`, `predicate_uses_exec`, `pred_sanity_check`; uses global `state`/`options` heavily (`cwd_dir_fd`, `rel_pathname`, `exit_status`, debug flags).
- **Dependencies:** `apply_predicate` (from `util.c`), stat-time helpers (`get_stat_atime/mtime/ctime/birthtime`), gnulib I/O/path helpers (`areadlinkat`, `base_name`, `fnmatch`, quoting/error helpers), SELinux hooks (`options.x_getfilecon`).
- **Integration role:** Leaf and operator execution layer called by expression-tree traversal; side effects here drive output, deletion, exec, pruning, quit, and exit status mutation.
- **Risks:** Global mutable state makes behavior context-sensitive; deletion race/error paths are subtle (`EISDIR`, `ENOENT`, `ignore_readdir_race`); `pred_quit` exits process immediately; birthtime availability handling is platform-fragile; symlink/`-xtype` logic depends on stat policy consistency.
- **Study notes:** Track which predicates require stat/type/inode vs not (optimization-critical); read alongside `tree.c:get_pred_cost` and `util.c:get_info` to understand lazy metadata fetching.

## `sources/base-system/findutils/find/print.c`
- **Purpose:** Parses `-printf/-fprintf` format strings into segments and renders per-file output safely-ish with quoting, time formatting, and metadata conversions.
- **Important symbols/config:** `make_segment`, `insert_fprintf`, `pred_fprintf`, `do_fprintf`, `format_date`, `ctime_format`, `do_time_format`, `checked_*` wrappers; segment kinds `KIND_PLAIN/KIND_FORMAT/KIND_STOP`; updates predicate requirements (`need_stat`, `need_type`, `need_inum`, `p_cost`).
- **Dependencies:** `insert_primary_withpred` (`util.c`), global `state/options`, gnulib helpers (`human_readable`, `filemodestring`, `print_quoted`, `areadlinkat`), SELinux context callback.
- **Integration role:** Bridges parser and executor for formatted actions; contributes cost/metadata requirements used by optimizer and lazy-stat pipeline.
- **Risks:** Complex format parsing (escapes, width/precision, reserved directives) can be bug-prone; static buffers in time formatting imply non-reentrancy/thread unsafety; locale/strftime edge cases handled with heuristic digit-diff logic.
- **Study notes:** `%A/%B/%C/%T` date-subformat path is split between parse-time and eval-time; `%Y` symlink target typing has special error code mapping (`N`, `L`, `?`).

## `sources/base-system/findutils/find/print.h`
- **Purpose:** Public interface for print-format segment construction.
- **Important symbols/config:** Declarations for `make_segment` and `insert_fprintf`; forward declarations for `segment`, `predicate`, parser/value structs.
- **Dependencies:** `defs.h` for core type definitions.
- **Integration role:** Shared contract for parser-side code invoking print segment builder without exposing implementation internals.
- **Risks:** Thin API relies on caller discipline for ownership/lifetime of mutable `format` buffers and predicate fields.
- **Study notes:** Minimal surface; behavior is defined almost entirely in `print.c`.

## `sources/base-system/findutils/find/sharefile.c`
- **Purpose:** Deduplicates opened output files so multiple actions targeting same inode/device share one `FILE*`; closes all at teardown.
- **Important symbols/config:** `sharefile_init`, `sharefile_fopen`, `sharefile_destroy`; `SharefileEntry` keyed by `(st_dev, st_ino)`; hash callbacks `entry_hashfunc`, `entry_comparator`, `entry_free`.
- **Dependencies:** gnulib hash table and cloexec helpers; stdio/fstat/fileno; fatal error path via `fatal_nontarget_file_error`.
- **Integration role:** Centralized output-stream manager used by print-style predicates; prevents duplicate opens and centralizes close/flush error handling.
- **Risks:** `sharefile_fopen` opens file before dedup lookup (extra open/close churn); inode/device identity semantics can be surprising on unusual FS layers; destruction assumes ownership of all stored `FILE*`.
- **Study notes:** Important for understanding why `cleanup()` later nulls stream pointers in predicates after `sharefile_destroy`.

## `sources/base-system/findutils/find/sharefile.h`
- **Purpose:** Opaque handle API for shared-file subsystem.
- **Important symbols/config:** `typedef void *sharefile_handle`; `sharefile_init`, `sharefile_fopen`, `sharefile_destroy`.
- **Dependencies:** stdio/stdlib only.
- **Integration role:** Encapsulation boundary used by broader find runtime state.
- **Risks:** Opaque `void*` trades type safety for C ABI simplicity.
- **Study notes:** Implementation details intentionally hidden; see `sharefile.c` for behavior and ownership rules.

## `sources/base-system/findutils/find/tree.c`
- **Purpose:** Builds predicate list into expression tree, validates syntax, estimates cost/success rates, and performs optimization/reordering.
- **Important symbols/config:** Parsing/build path `get_expr`, `scan_rest`, `build_expression_tree`; optimization path `opt_expr`, `predlist_merge_sort`, `do_arm_swaps`, `consider_arm_swap`; cost model `costlookup`, `get_pred_cost`, `estimate_costs`; diagnostics `print_tree`, `print_predicate`.
- **Dependencies:** Parser table hooks (`find_parser`, `parse_*`), predicate funcs from `pred.c`, global `options/state`, fnmatch for start-point matching.
- **Integration role:** Core planner between command-line parse and per-file execution; determines evaluation order and thus performance/side-effect ordering constraints.
- **Risks:** Optimization correctness depends on side-effect detection and normalization invariants; cost table maintenance burden (missing entries only warn); function-pointer sorting/searching is nontrivial portability-sensitive logic.
- **Study notes:** Reordering is group-bounded by side effects and operator precedence; `pred_fprintf` is special-cased because its cost is computed from parsed format segments.

## `sources/base-system/findutils/find/util.c`
- **Purpose:** Shared runtime utilities: predicate insertion, option parsing/defaults, stat/link policy, predicate application, cleanup, and error reporting.
- **Important symbols/config:** `insert_primary*`, `process_leading_options`, `set_option_defaults`, `apply_predicate`, `get_statinfo/get_info`, `optionh_stat/optionl_stat/optionp_stat`, `cleanup`, `complete_pending_exec*`, `default_prints`, error helpers (`nonfatal_*`, `fatal_*`).
- **Dependencies:** global `state/options`, cwd/save/restore helpers, fd leak checker, quoting/error infra, exec batching (`bc_do_exec`), sharefile subsystem.
- **Integration role:** Execution glue connecting parser/tree/predicate modules with filesystem traversal state and process lifecycle.
- **Risks:** High coupling via globals; cleanup order is critical (pending execs, shared files, cwd restore, fd checks); stat fallback behavior and symlink policy can alter predicate semantics in corner cases; duplicate-error suppression may hide repeated failures by design.
- **Study notes:** `apply_predicate` is the choke point for lazy metadata fetch + success accounting; symlink semantics are centralized here (`following_links` and `xstat` selection), which explains behavior in `pred_xtype` and other predicates.

