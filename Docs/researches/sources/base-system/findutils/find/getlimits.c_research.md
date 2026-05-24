# Research: sources/base-system/findutils/find/getlimits.c

Source group: `group-002078-3d587e11882e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/findutils/find/.gitignore`
- **Purpose:** Ignore local build artifacts for the `find/` subdir.
- **Important symbols/configuration:** Ignores object files (`/*.o`), editor backups (`/*~`), generated build files (`/Makefile`, `/Makefile.in`), built binaries (`/find`, `/getlimits`), and static lib (`/libfindtools.a`).
- **Dependencies:** Tied to Automake/Autoconf output naming conventions.
- **Integration role:** Keeps source tree clean for repo-wide work and patch review.
- **Risks:** If build outputs change names/locations, stale artifacts may start appearing in git status.
- **Study notes:** Good quick map of expected generated outputs in this directory.

## `sources/base-system/findutils/find/Makefile.am`
- **Purpose:** Automake recipe for building GNU `find` and related local artifacts/tests.
- **Important symbols/configuration:**  
  - `bin_PROGRAMS = find`, source `ftsfind.c` (legacy `oldfind` removed).  
  - `noinst_LIBRARIES = libfindtools.a` from core modules (`parser.c`, `pred.c`, `exec.c`, etc.).  
  - `AM_CPPFLAGS` defines include roots and `LOCALEDIR`.  
  - `LDADD` links internal libs + gnulib + optional platform libs (`SELinux`, `clock`, `mbrtowc`, etc.).  
  - `SUBDIRS = . testsuite`, plus manpage lint and coverage cleanup targets.
- **Dependencies:** Heavy on gnulib and top-level `lib/`, plus localization/tooling (`man-lint.sh`).
- **Integration role:** Central build/link contract for all runtime modules in this folder.
- **Risks:** Duplicate/long link flags can hide order-sensitive linker issues; portability relies on configure-time lib detection.
- **Study notes:** Start here to understand module boundaries and final binary composition.

## `sources/base-system/findutils/find/defs.h`
- **Purpose:** Core shared header defining data model, function contracts, global options/state, and predicate infrastructure.
- **Important symbols/configuration:**  
  - Include-order guard requiring `config.h` first.  
  - `struct predicate` + `PRED_FUNC`, parser table types, operator/type enums, cost model (`EvaluationCost`).  
  - Action payload structs (`exec_val`, `format_val`, time/size/perm/regex argument unions).  
  - Global runtime structs: `struct options` and `struct state`; extern globals in `finddata.c`.  
  - Large cross-module API surface (`parse_*`, `pred_*`, tree/util helpers, stat wrappers).
- **Dependencies:** System headers, SELinux headers, gnulib headers (`timespec`, `buildcmd`, `quotearg`, etc.).
- **Integration role:** ABI-like contract among parser/evaluator/traversal/execution modules.
- **Risks:** Very high coupling; global mutable state (`options`, `state`) reduces test isolation and thread safety.
- **Study notes:** Learn `predicate` fields and `options/state` first; they explain most runtime behavior.

## `sources/base-system/findutils/find/exec.c`
- **Purpose:** Implements `-exec`, `-execdir`, `-ok`, `-okdir` execution mechanics.
- **Important symbols/configuration:**  
  - `impl_pred_exec()` handles `{}` substitution modes (`;` vs `+`) and per-file/per-batch behavior.  
  - `initialize_wd_for_exec()`/`record_exec_dir()` manage secure cwd handling for `*dir` variants.  
  - `launch()` performs fork/exec/wait, debug logging (`DebugExec`), exit-status propagation semantics.
- **Dependencies:** `buildcmd` framework, cwd save/restore, fd leak checker, global `options/state`.
- **Integration role:** Execution backend used by parsed exec predicates; feeds process outcomes into find’s overall exit status.
- **Risks:** Fork/exec error paths are complex; cwd and stdin handling are security-sensitive; behavior differs subtly between `;` and `+`.
- **Study notes:** Track `exec_val` lifecycle from parser setup to `bc_do_exec()`/`launch()` callbacks.

## `sources/base-system/findutils/find/find.1`
- **Purpose:** Authoritative user-facing manual for GNU `find` behavior, options, predicates, actions, and caveats.
- **Important symbols/configuration:**  
  - Documents semantics for symlink modes (`-H/-L/-P`), optimizer levels (`-O`), debug flags (`-D`), `-files0-from`, and action behaviors.  
  - Explicit security guidance (`-exec` vs `-execdir`, PATH safety).  
  - Standards, compatibility history, and behavioral changes.
- **Dependencies:** Reflects implementation in parser/predicate/traversal modules and POSIX constraints.
- **Integration role:** Spec baseline for validating code behavior and regression expectations.
- **Risks:** Drift between code and man page can create user-visible bugs and support churn.
- **Study notes:** Use this as behavior oracle when reading parser/evaluator code paths.

## `sources/base-system/findutils/find/finddata.c`
- **Purpose:** Defines process-global runtime objects declared in `defs.h`.
- **Important symbols/configuration:** `struct options options; struct state state; struct saved_cwd *initial_wd = NULL;`
- **Dependencies:** `save-cwd.h`, `defs.h`.
- **Integration role:** Single storage location backing nearly all module interactions.
- **Risks:** Global-state reliance makes reentrancy/concurrency impractical and complicates unit testing.
- **Study notes:** Minimal file, but critical linkage anchor.

## `sources/base-system/findutils/find/fstype.c`
- **Purpose:** Filesystem-type and mount-device helpers used by predicates like `-fstype` and traversal constraints.
- **Important symbols/configuration:**  
  - Cached mount list via `get_file_system_list()`.  
  - `filesystem_type()` with per-device cache and uncached resolver.  
  - `is_used_fs_type()` optimization helper for parser-level simplification (`-fstype` -> `-false` case).  
  - `get_mounted_devices()` utility for mount-device enumeration.
- **Dependencies:** gnulib mountlist APIs, stats, optional AFS-specific logic, global `options.xstat`.
- **Integration role:** Bridges runtime file `stat` data with mount metadata for semantic predicates and optimizations.
- **Risks:** Mount tables can be stale/duplicated; platform-specific AFS and mount behavior introduces portability edge cases.
- **Study notes:** Important for understanding optimizer assumptions around `-fstype`.

## `sources/base-system/findutils/find/ftsfind.c`
- **Purpose:** Main executable entry and FTS-based traversal engine for `find`.
- **Important symbols/configuration:**  
  - `ftsoptions` defaults include `FTS_NOSTAT`, `FTS_CWDFD`, and cycle-check flags.  
  - Traversal pipeline: `process_all_startpoints()` -> `find()` -> `consider_visiting()` -> `visit()` -> `apply_predicate()`.  
  - Handles startpoint sources (`argv` vs `-files0-from`), depth/mindepth/maxdepth logic, race-ignore behavior, loop diagnostics, pending execdir flushing.
  - `main()` sets locale/i18n, parses leading options and expression tree, runs cleanup/final status.
- **Dependencies:** gnulib FTS + argv iterator + cwd/fd utilities, parser/tree/predicate subsystems, shared globals.
- **Integration role:** Orchestrator connecting parsing, traversal, predicate evaluation, and process exit semantics.
- **Risks:** Many edge paths (FTS errors, cwd restore failures, symlink loops, stdin conflicts with `-ok`) can affect correctness and exit code.
- **Study notes:** Read alongside `parser.c` and predicate implementations to see full command lifecycle.

## `sources/base-system/findutils/find/getlimits.c`
- **Purpose:** Small helper tool printing platform numeric limits used by build/test workflows.
- **Important symbols/configuration:** Outputs `INT_MAX`, `UID_T_MAX`, `GID_T_MAX` and corresponding overflow values (`*_OFLOW`), using `decimal_absval_add_one()`.
- **Dependencies:** `intprops.h`, `system.h`, standard integer/type headers.
- **Integration role:** Auxiliary diagnostic program (`noinst_PROGRAMS`) rather than runtime `find` path.
- **Risks:** Mostly low; relies on type macros and string math assumptions.
- **Study notes:** Useful for portability/debugging around boundary-value parsing.

## `sources/base-system/findutils/find/parser.c`
- **Purpose:** Parses command-line expression into predicate nodes with metadata for evaluation and optimization.
- **Important symbols/configuration:**  
  - `parse_table[]` maps token names to argument class, parse callback, and predicate function.  
  - `find_parser()` resolves tokens (including special `-newerXY`).  
  - `set_follow_state()` wires symlink mode into stat/getfilecon function pointers.  
  - Many `parse_*` handlers build predicates, set side effects/default-print suppression, estimate success rates, and validate arguments.  
  - Security checks: `check_path_safety()` for `-execdir`/`-okdir`; combination checks (`-delete` with `-prune`).
- **Dependencies:** broad: gnulib parsing/regex/mode/date/SELinux helpers, `defs.h`, `buildcmd`.
- **Integration role:** Front-door semantic compiler from CLI text to executable expression tree contracts consumed by traversal/evaluator.
- **Risks:** Large, stateful parser surface; subtle positional/global option interactions; many fatal-exit branches; argument mutation in some parsers (`-size`).
- **Study notes:** Focus on `parse_table`, `insert_exec_ok`, `parse_newerXY`, and option-side-effect setters (`depth`, follow mode, warnings).

