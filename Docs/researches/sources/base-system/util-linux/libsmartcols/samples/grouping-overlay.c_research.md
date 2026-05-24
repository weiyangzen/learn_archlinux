# Research: sources/base-system/util-linux/libsmartcols/samples/grouping-overlay.c

Source group: `group-009268-1f354cbf9ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/Makemodule.am`
- **Purpose:** Automake fragment defining `check_PROGRAMS` sample binaries for `libsmartcols` and their per-target sources/flags/libs.
- **Important symbols/configuration:** `sample_scols_cflags`, `sample_scols_ldadd`, conditional `if HAVE_OPENAT` gate for `sample-scols-tree`, and per-program `_SOURCES/_LDADD/_CFLAGS`.
- **Dependencies:** `libsmartcols.la` for all samples; `libcommon.la` added for samples that use util-linux shared helpers (`c.h`, `strutils`, etc.).
- **Integration role:** Hooks sample binaries into test/build pipeline (via `check_PROGRAMS`), exercising rendering modes and APIs.
- **Risks:** Build skew if new sample file isn’t listed consistently; conditional tree sample silently omitted when `openat` unavailable.
- **Study notes:** Good map of which samples are “pure libsmartcols” vs util-linux-helper-dependent.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/colors.c`
- **Purpose:** Demonstrates column/line/cell color APIs and terminal-width options.
- **Important symbols/configuration:** `setup_columns`, `add_line`, CLI options `--maxout`, `--width`; `scols_column_set_color`, `scols_line_set_color`, `scols_cell_set_color`.
- **Dependencies:** util-linux helper headers (`c.h`, `strutils.h`, `xalloc.h`) plus `libsmartcols`.
- **Integration role:** Example for styling granularity and TTY-gated color enablement (`isatty(STDOUT_FILENO)`).
- **Risks:** Help long option declares argument for `--help` (`1`) though used as flag; ANSI color escape literals are terminal-dependent.
- **Study notes:** Shows precedence layering (column defaults, then line/cell overrides).

### FILE: `sources/base-system/util-linux/libsmartcols/samples/continuous-json.c`
- **Purpose:** Streams table output incrementally in JSON mode.
- **Important symbols/configuration:** `scols_table_enable_json(tb, 1)`, `scols_table_print_range(tb, line, NULL)` per newly added line, explicit `fflush`.
- **Dependencies:** `libsmartcols`, util-linux `c.h`/`xalloc.h`.
- **Integration role:** Pattern for continuous producers emitting partial table updates without waiting for full dataset.
- **Risks:** Consumers may expect one complete JSON document; repeated range printing can be format-sensitive depending on libsmartcols JSON framing.
- **Study notes:** Minimal continuous output variant compared with richer `continuous.c`.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/continuous.c`
- **Purpose:** Demonstrates live-updating cell content and incremental terminal redraw.
- **Important symbols/configuration:** `TIME_PERIOD`, `scols_line_refer_data` for mutable external buffer, `scols_table_print_range` + `\r` for in-place refresh.
- **Dependencies:** `timeutils.h` (`time_diff`, `xusleep`), `xalloc.h`, `libsmartcols`.
- **Integration role:** Example for progress/status lines where cell text changes over time.
- **Risks:** `timecell` allocated per row and never freed explicitly in sample flow; strict `tv_sec` equality check can be timing-fragile under delays.
- **Study notes:** Key concept is data ownership/reference semantics (`refer_data`) to avoid repeated set calls.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/fromfile.c`
- **Purpose:** Loads column definitions and row data from files, supports tree composition and filter expressions.
- **Important symbols/configuration:** `parse_column` (`scols_column_set_properties`), `parse_column_data`, `compose_tree`, `init_filter`, `apply_filter`; options for JSON/raw/export/maxout/minout/width/filter/tree columns.
- **Dependencies:** util-linux helpers (`optutils`, `mangle`, `path`, `strutils`, `xalloc`) and `libsmartcols` filter/tree APIs.
- **Integration role:** Most feature-complete sample; approximates real utility behavior with external schema/data input.
- **Risks:** Naive filter application removes lines while iterating (works here but complexity-sensitive); assumes `--nlines` matches input data volume; parent/id linkage errors can silently produce partial trees.
- **Study notes:** Valuable reference for integrating `libscols_filter` (parse -> holder resolution -> assignment -> apply).

### FILE: `sources/base-system/util-linux/libsmartcols/samples/grouping-overlay.c`
- **Purpose:** Demonstrates line grouping overlays and linking lines into groups independent of strict parent-child tree.
- **Important symbols/configuration:** `SCOLS_FL_TREE` + wrapped `DATA` column with newline chunk callbacks; `scols_table_group_lines`, `scols_line_link_group`.
- **Dependencies:** `libsmartcols`, util-linux common headers for CLI and parsing.
- **Integration role:** Shows advanced visualization where logical grouping crosses ordinary insertion structure.
- **Risks:** Overlay grouping semantics can be hard to reason about if combined with deep trees; sample relies on implicit ordering effects.
- **Study notes:** Contrast with `grouping-simple.c` to understand group anchor vs linked member behavior.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/grouping-simple.c`
- **Purpose:** Basic demonstration of tree hierarchy plus grouped substructures.
- **Important symbols/configuration:** Same wrap setup as overlay sample; `scols_table_group_lines` and `scols_line_link_group` with a single main group (`g1`).
- **Dependencies:** `libsmartcols` and util-linux support headers.
- **Integration role:** Intro sample for grouping without as much cross-group overlay complexity.
- **Risks:** Group relationships are non-obvious from insertion order alone; easy to misread expected output without stepping through links.
- **Study notes:** Useful baseline before reading overlay variant.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/maxout.c`
- **Purpose:** Minimal sample showing `maxout` width-filling with simple 3-column output.
- **Important symbols/configuration:** `scols_table_enable_maxout`, right-aligned `RIGHT` column (`SCOLS_FL_RIGHT`), fixed repeated row insertion.
- **Dependencies:** `libsmartcols` + util-linux `c.h`/`nls.h`.
- **Integration role:** Smoke-test style sample for width allocation and padding behavior.
- **Risks:** Sparse error-path diagnostics (falls through `goto done`); no CLI makes it less flexible for regression probing.
- **Study notes:** Good tiny starting point for understanding baseline table lifecycle.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/title.c`
- **Purpose:** Demonstrates table title cell alignment/color/padding customizations.
- **Important symbols/configuration:** `scols_table_get_title`, `scols_cell_set_flags` (`LEFT/RIGHT/CENTER`), `scols_new_symbols` + `scols_symbols_set_title_padding`.
- **Dependencies:** `libsmartcols`, util-linux helpers.
- **Integration role:** Shows how title rendering can be tuned independently from body columns.
- **Risks:** Similar longopt quirk: `--help` configured with argument in table; repeated `scols_print_table` can surprise consumers expecting single render.
- **Study notes:** Good reference for symbol object lifetime (`set_symbols` then `unref_symbols`).

### FILE: `sources/base-system/util-linux/libsmartcols/samples/tree.c`
- **Purpose:** Directory tree/list printer sample with formatting-mode switches, sorting, and output-range printing.
- **Important symbols/configuration:** `setup_columns(notree)`, global `sort_column` with comparator, recursive `add_children` using `openat`/`fstatat`, options for csv/list/raw/json/export/ascii/sort/tree-sort/range.
- **Dependencies:** POSIX FS APIs (`openat`, `fdopendir`, `readdir`, `fstatat`), util-linux helpers (`xstrmode`, `size_to_human_string`, `is_dotdir_dirent`), `libsmartcols`.
- **Integration role:** Closest sample to a real utility; exercises tree mode, sorting APIs, and partial printing.
- **Risks:** Deep directory recursion can be expensive; unreadable directories are skipped silently; global `sort_column` couples setup/usage.
- **Study notes:** Strong example of when to use `set_data` (copies) vs `refer_data` (adopts allocated memory).

### FILE: `sources/base-system/util-linux/libsmartcols/samples/wrap-repeat.c`
- **Purpose:** Reprints the same wrapped single-row range twice to verify stable wrap behavior across repeated render calls.
- **Important symbols/configuration:** Maxout enabled; last column `SCOLS_FL_WRAP`; two `scols_table_print_range(tb, ln, ln)` calls separated by blank lines.
- **Dependencies:** Only `stdio/stdlib` and `libsmartcols` (no util-linux helper stack).
- **Integration role:** Focused regression-style sample around idempotent wrapping/render state.
- **Risks:** No error checks for allocation/API failures; assumes table state remains valid across repeated range prints.
- **Study notes:** Useful microcase for tracking caching/state bugs in wrapping implementation.

### FILE: `sources/base-system/util-linux/libsmartcols/samples/wrap.c`
- **Purpose:** Demonstrates wrapping across multiple columns in a tree, with optional export/raw/json modes.
- **Important symbols/configuration:** Column flags include `SCOLS_FL_TREE`, `SCOLS_FL_WRAP`, `SCOLS_FL_RIGHT`; `gen_text` creates long deterministic payloads; mode chosen from first CLI arg.
- **Dependencies:** util-linux helpers (`strutils`, `xalloc`, `c.h`) and `libsmartcols`.
- **Integration role:** Main sample for multiline wrapping behavior under different output backends.
- **Risks:** CLI parsing is ad hoc (single positional mode only); behavior differs significantly by output mode, so visual comparisons need explicit mode control.
- **Study notes:** Good for testing width negotiation with mixed wrapped/right-aligned/tree columns.

