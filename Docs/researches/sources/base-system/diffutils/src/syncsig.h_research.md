# Research: sources/base-system/diffutils/src/syncsig.h

Source group: `group-001474-5808bb41f280`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/diffutils/src/sdiff.c`
- **Purpose:** Implements `sdiff` CLI, including pass-through side-by-side mode and interactive merge mode (`-o FILE`) that drives `diff` as a child process and writes merged output.
- **Important symbols/config:** `PROGRAM_NAME`, `SDIFF_BUFSIZE`, `editor_program` (`$EDITOR` override), dynamic `diffargv` via `diffarg`, `suppress_common_lines`, `output`; option tables `shortopts`/`longopts`; `line_filter` plus `lf_*` helpers; signal state (`sigs`, `catchsig`, `trapsigs`, `checksigs`); temp-file state (`tmpname`, `temporary_file`).
- **Dependencies:** Heavy gnulib use (`xalloc`, `dirname`, `system-quote`, `version-etc`, `error`, `quote`, `c-stack`, etc.), POSIX process/signal APIs (`fork/execvp/pipe/waitpid`, fallback `popen/system`).
- **Integration role:** Orchestrates an external `diff` invocation with `--sdiff-merge-assist`; consumes assist records in `interact()` (`iN,M` common-run and `cN,M` conflict-run) and pulls corresponding lines from original files for edit/selection commands.
- **Risks:** Global mutable signal/process state; async-signal constraints and legacy `signal` fallback races; temp-file lifecycle correctness under interrupts; parsing trust in diff-assist protocol (`fatal(diff_help)` on malformed lines); interactive command parser complexity.
- **Study notes:** Verify where `--sdiff-merge-assist` is emitted (in `side.c` path), and audit EOF/error behavior in `lf_snarf` + `interact` for very long or malformed lines.

### FILE: `sources/base-system/diffutils/src/side.c`
- **Purpose:** Emits side-by-side diff format (`-y`) and merge-assist metadata used by `sdiff` interactive mode.
- **Important symbols/config:** `print_sdiff_script`, `print_sdiff_common_lines`, `print_sdiff_hunk`, `print_1sdiff_line`, `print_half_line`; layout controls `sdiff_half_width`, `sdiff_column2_offset`, `tabsize`, `expand_tabs`, `left_column`, `suppress_common_lines`, `sdiff_merge_assist`.
- **Dependencies:** `diff.h` globals (`curr.file`, options, output stream, color contexts), multibyte width handling via `mcel_scan`/`c32width`, checked arithmetic (`ckd_add`).
- **Integration role:** Converts edit script hunks into visible side-by-side output and, when enabled, emits machine-readable records (`i...`, `c...`) that `sdiff.c` consumes to synchronize interactive decisions with source line streams.
- **Risks:** Output alignment correctness depends on multibyte width assumptions and control-character handling (`\r`, `\b`, tabs); truncation at bounds may hide tail text; protocol/output coupling with `sdiff.c` is brittle if markers change.
- **Study notes:** Trace exact semantics of separator transforms (`|` to `/` or `\` when newline mismatch) and color context transitions for add/delete lines.

### FILE: `sources/base-system/diffutils/src/syncsig.c`
- **Purpose:** Provides synchronous signal consumption API: catch asynchronously, queue counts, poll/deliver at safe points.
- **Important symbols/config:** `catchable[]` signal set; `signal_count[]` and `possible_signal_count`; `syncsig_install`, `syncsig_uninstall`, `syncsig_poll`, `syncsig_deliver`; compatibility macros for platforms lacking `sigaction` features.
- **Dependencies:** `syncsig.h` flags, POSIX signals/masks (`sigaction`, `sigprocmask`, `raise`), `countof`.
- **Integration role:** Shared utility for programs needing periodic, non-reentrant signal handling; used in `util.c` to reset colors and deliver signals safely during output.
- **Risks:** Static global state means single-thread-only semantics; non-`sigaction` path documents unavoidable races; queue is count-based (not timestamped/ordered beyond poll scan order); assumes signal numbers index `signal_count`.
- **Study notes:** Review platform edge cases around `SIGTSTP` remap to `SIGSTOP` in `syncsig_deliver` and behavior when handlers were previously custom/ignored.

### FILE: `sources/base-system/diffutils/src/syncsig.h`
- **Purpose:** Public interface and behavior contract for synchronous signal module.
- **Important symbols/config:** Flags `SYNCSIG_TSTP`, `SYNCSIG_TTIN`, `SYNCSIG_TTOU`; API functions `syncsig_install/poll/deliver/uninstall`.
- **Dependencies:** Consumed by modules that need controlled signal processing (e.g., output/color paths).
- **Integration role:** Defines lifecycle expectations: install once, poll frequently, deliver promptly, uninstall then final poll handling.
- **Risks:** API correctness depends on caller discipline (periodic polling, proper install/uninstall ordering).
- **Study notes:** Caller guidance in comments is important; this header intentionally encodes operational constraints, not just function signatures.

### FILE: `sources/base-system/diffutils/src/system.c`
- **Purpose:** OS-sensitive helpers for file identity and reliable stat-based size retrieval.
- **Important symbols/config:** `same_file` (inode/device plus attribute/birthtime cross-checks), `stat_size` (rejects unreliable sizes for non-regular/suspect files), `care_about_symlink_size` feature gate.
- **Dependencies:** `system.h` abstractions/macros (`SAME_INODE`, `get_stat_*`, `timespec_cmp`), platform conditionals for Linux/*BSD/AIX/Cygwin/Android quirks.
- **Integration role:** Defensive substrate for higher-level diff/cmp logic to avoid incorrect “same file” or bogus size assumptions on buggy/network/virtual filesystems.
- **Risks:** Heuristic fallbacks can still misclassify rare cases; platform-specific branches may drift as kernels/filesystems change.
- **Study notes:** The in-code filesystem bug catalog is operationally important context; compare with callers that rely on strict identity or fast-size short-circuiting.

### FILE: `sources/base-system/diffutils/src/system.h`
- **Purpose:** Central portability header for diffutils source files.
- **Important symbols/config:** Core includes; i18n macros `_`/`N_`; debug assertion macro `dassert`; type aliases `lin` and format token `pI`; inline `floor_log2`; defaults like `NULL_DEVICE`, `file_name_cmp`, `initialize_main`.
- **Dependencies:** `config.h`, gnulib headers (`idx`, `same-inode`, `stat-time`, `verify`, etc.), POSIX headers.
- **Integration role:** Normalizes platform/compiler behavior and shared types used across nearly all source modules.
- **Risks:** Header-level macro policies can silently alter behavior project-wide; incorrect config/header ordering can break portability assumptions.
- **Study notes:** `lin` = `ptrdiff_t` and `LIN_MAX == IDX_MAX` is a key invariant for line indexing across diff internals.

### FILE: `sources/base-system/diffutils/src/util.c`
- **Purpose:** Shared runtime utilities: error/message queueing, output stream setup/teardown (including `pr` pagination), signal-safe color handling, script/hunk printing helpers, line output/rendering, and hunk analysis.
- **Important symbols/config:** Message queue (`struct msg`, `message`, `print_message_queue`), output lifecycle (`setup_output`, `begin_output`, `finish_output`), signal bridge (`process_signals`, `cleanup_signal_handlers`), palette parser (`set_color_palette`, `parse_diff_color`, `get_funky_string`), rendering (`print_1_line_nl`, `output_1_line`, `set_color_context`), edit-script helpers (`print_script`, `analyze_hunk`).
- **Dependencies:** `diff.h` global option/state, `syncsig` module, multibyte char utilities (`mcel`), regex (`ignore_regexp` path), subprocess APIs for optional `pr`.
- **Integration role:** Cross-cutting glue used by multiple output styles (`normal/context/unified/sdiff`), and the place where signal polling is integrated into output loops to preserve terminal/color state.
- **Risks:** Stateful globals (`outfile`, color context, queued messages) complicate reentrancy/testability; palette parsing is permissive but failure-prone; subprocess error propagation around `pr` must remain consistent across fork/popen paths.
- **Study notes:** `analyze_hunk` drives “trivial/ignorable” hunk suppression semantics; understanding whitespace/regex interaction here is key for behavior under ignore flags.

