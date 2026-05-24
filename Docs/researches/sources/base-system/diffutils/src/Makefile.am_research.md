# Research: sources/base-system/diffutils/src/Makefile.am

Source group: `group-001473-d8eceefd9fca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/diffutils/src/Makefile.am`
- **Purpose:** Automake build spec for `cmp`, `diff`, `diff3`, and `sdiff`.
- **Important symbols/config:** `bin_PROGRAMS`, shared `LDADD` stack, per-tool `*_SOURCES`, generated `paths.h` (`DEFAULT_DIFF_PROGRAM`, `LOCALEDIR`), generated `version.c`/`version.h`.
- **Dependencies:** Links `../lib/libdiffutils.a` plus gnulib/system libs (`LIBINTL`, `LIBSIGSEGV`, `LIBUNISTRING`, threading/locale/random/etc).
- **Integration role:** Centralizes compile/link flags and generated metadata consumed by runtime (`Version`, default diff path, locale path).
- **Risks:** Build-time generated headers/sources (`paths.h`, `version.*`) can go stale or mismatch if maintainer-clean rules aren’t respected.

### FILE: `sources/base-system/diffutils/src/analyze.c`
- **Purpose:** Core 2-file diff analysis pipeline: preprocess lines, run sequence algorithm, postprocess, emit change script, dispatch output style.
- **Important symbols/config:** `discard_confusing_lines`, `shift_boundaries`, `build_script` / `build_reverse_script`, `diff_2_files`, `compareseq` via `<diffseq.h>` macro configuration.
- **Dependencies:** `diff.h` globals/options (`minimal`, `brief`, `output_style`, ignore options), I/O prep from `read_files`, output functions from other modules.
- **Integration role:** Sits between file loading/hashing (`io.c`) and all output renderers (`normal/context/ed/ifdef/side`).
- **Risks:** Heavy reliance on sentinel/offset invariants (`changed[-1]`, `changed[len]` assumptions), heuristic thresholds affect correctness/perf tradeoffs, memory pressure on large files.

### FILE: `sources/base-system/diffutils/src/cmp.c`
- **Purpose:** Implements `cmp` byte-by-byte comparison CLI and execution path.
- **Important symbols/config:** option parsing (`-b/-c/-i/-l/-n/-s`), `comparison_type`, `ignore_initial[]`, `bytes`, `cmp()`, `block_compare()`, `file_position()`.
- **Dependencies:** gnulib helpers (`cmpbuf`, `xstrtoimax`, `quote`, `error`), locale/i18n, binary mode handling.
- **Integration role:** Separate executable sharing common portability/runtime helpers with `diff` tools.
- **Risks:** Complex fast paths (same file, `/dev/null` stdout, size-based early exit) are easy to regress; subtle seek/non-seek behavior and overflow handling are correctness-critical.
- **Study note:** Block-size setup loop appears to reference `stat_buf[0]` for both files; worth verifying if intentional or a copy/paste bug.

### FILE: `sources/base-system/diffutils/src/context.c`
- **Purpose:** Renders context (`-c`) and unified (`-u`) output from change scripts.
- **Important symbols/config:** `print_context_header`, `print_context_script`, `pr_context_hunk`, `pr_unidiff_hunk`, `find_hunk`, `mark_ignorable`, `find_function`.
- **Dependencies:** `diff.h` globals (`context`, regex buffers, color settings, file labels, time format), hunk analysis helpers.
- **Integration role:** Output-stage formatter used after `analyze.c` constructs script.
- **Risks:** Function-header search cache (`find_function_last_*`) and hunk splitting thresholds can produce surprising grouping; timestamp/locale formatting has portability branches.

### FILE: `sources/base-system/diffutils/src/diff.c`
- **Purpose:** Main `diff` CLI, option/state initialization, and top-level comparison orchestration.
- **Important symbols/config:** very large option matrix, `specify_style`, regex list aggregation (`add_regexp`/`summarize_regexp_list`), `compare_files`, `compare_prepped_files`.
- **Dependencies:** Directory logic (`dir.c`), file comparison core (`analyze.c`/`io.c`), all output modules, many gnulib APIs.
- **Integration role:** Entry point binding all subsystems: parse options -> set globals -> compare files/dirs -> emit output/messages.
- **Risks:** Dense branching for file types (regular/dir/symlink/special/nonexistent) and options (`-N/-P/--no-dereference/...`) is high regression surface.

### FILE: `sources/base-system/diffutils/src/diff.h`
- **Purpose:** Shared public/internal interface for diffutils source files.
- **Important symbols/config:** core enums (`output_style`, `changes`, whitespace modes, color modes), `struct file_data`, `struct comparison`, `struct change`, global option variables, function prototypes.
- **Dependencies:** `system.h`, regex, stdio, gnulib macros/types (`lin`, `idx_t`, attributes).
- **Integration role:** Contract layer; most modules communicate via these globals/types.
- **Risks:** Many mutable globals increase coupling; correctness depends on cross-module invariants in `file_data` and change scripts.

### FILE: `sources/base-system/diffutils/src/diff3.c`
- **Purpose:** Implements `diff3` (3-way compare/merge) by invoking `diff` twice, parsing normal diff output, and synthesizing 3-way blocks.
- **Important symbols/config:** `diff_block`, `diff3_block`, `make_3way_diff`, `using_to_diff3_block`, `process_diff`, `output_diff3_*`, `--diff-program`.
- **Dependencies:** External `diff` subprocess output format assumptions, gnulib process/I/O helpers.
- **Integration role:** Standalone executable, but logically layered atop `diff` semantics.
- **Risks:** Parser is tightly coupled to normal diff format; malformed/subtle output changes can break merging. Conflict-mode option compatibility logic is nontrivial.

### FILE: `sources/base-system/diffutils/src/dir.c`
- **Purpose:** Directory traversal, filtering, sorting, and pairwise dispatch for recursive/non-recursive directory diffs.
- **Important symbols/config:** `dir_read`, `diff_dirs`, `compare_names`, locale-sensitive sort fallback, `find_dir_file_pathname`, `dir_loop`.
- **Dependencies:** `exclude` patterns, filename utilities, parent `compare_files`.
- **Integration role:** Used by `diff.c` when either side is a directory.
- **Risks:** Locale collation errors use `setjmp/longjmp` fallback; case-insensitive matching has tie-resolution complexity; recursive loop detection relies on `same_file` ancestry.

### FILE: `sources/base-system/diffutils/src/ed.c`
- **Purpose:** Emits `ed`, forward-ed, and RCS-style scripts from change hunks.
- **Important symbols/config:** `print_ed_script`, `pr_forward_ed_script`, `print_rcs_script`, hunk printers.
- **Dependencies:** `analyze_hunk`, `print_script`, line buffers in `curr.file`.
- **Integration role:** One of multiple output backends selected by `output_style`.
- **Risks:** Ed-script dot-line escaping behavior is fragile; forward-ed format explicitly not safely replayable.

### FILE: `sources/base-system/diffutils/src/ifdef.c`
- **Purpose:** Emits merged `#ifdef`/custom formatted output (`-D`, `--*-group-format`, `--*-line-format`).
- **Important symbols/config:** format mini-language parser (`format_group`, `do_printf_spec`, conditional `%(A=B?T:E)`), `print_ifdef_script`.
- **Dependencies:** Global format strings and line/group state from `diff.c` + `diff.h`.
- **Integration role:** Specialized formatter enabling programmable diff output.
- **Risks:** Format parsing is permissive/fallback-heavy; malformed specs can produce surprising literals rather than hard failures in some paths.

### FILE: `sources/base-system/diffutils/src/io.c`
- **Purpose:** File ingestion and normalization for diff: binary sniffing, slurping, prefix/suffix trimming, line hashing/equivalence construction.
- **Important symbols/config:** `read_files`, `sip`, `slurp`, `prepare_text`, `find_identical_ends`, `find_and_hash_each_line`, `lines_differ`.
- **Dependencies:** whitespace/case/tab options, output style robustness, gnulib mb/wchar helpers (`mcel_scan`, `c32*`).
- **Integration role:** Supplies normalized line/equivalence vectors consumed by `analyze.c`.
- **Risks:** Most algorithmic complexity lives here; multibyte + whitespace-ignore interactions are subtle. Sentinel and buffer-growth logic are correctness/perf sensitive.

### FILE: `sources/base-system/diffutils/src/normal.c`
- **Purpose:** Emits classic “normal diff” hunks.
- **Important symbols/config:** `print_normal_script`, `print_normal_hunk`.
- **Dependencies:** hunk analysis (`analyze_hunk`), shared line-print/color utilities.
- **Integration role:** Default renderer when no alternate output style selected.
- **Risks:** Low algorithmic risk; mainly formatting correctness (line ranges, newline edge cases, color reset discipline).

