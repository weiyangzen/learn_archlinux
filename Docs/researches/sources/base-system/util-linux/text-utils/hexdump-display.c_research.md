# Research: sources/base-system/util-linux/text-utils/hexdump-display.c

Source group: `group-009512-77036514ff6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/text-utils/Makemodule.am`
- **Purpose:** Autotools module wiring for `text-utils` binaries, manpages, and sources.
- **Important symbols/config:** `BUILD_*` feature gates (`BUILD_BITS`, `BUILD_COLUMN`, `BUILD_HEXDUMP`, etc.), `usrbin_exec_PROGRAMS` vs `bin_PROGRAMS`, `MANPAGES`, `dist_noinst_DATA`.
- **Dependencies:** Links common libs (`libcommon.la`) and feature libs (`libsmartcols.la`, `libtcolors.la`, `ncurses`/`tinfo`, `MAGIC_LIBS`) per tool.
- **Integration role:** Build-time inclusion point controlling which classic text utilities ship.
- **Risks:** Subtle link/CFLAGS split for `ul`/`more` (`TINFO_CFLAGS` appended to `LDADD`) can be fragile across toolchains.
- **Study notes:** `test_more` reuses `more.c` with `-DTEST_PROGRAM`; useful for behavior regression focus.

## `sources/base-system/util-linux/text-utils/bits.1.adoc`
- **Purpose:** User contract for `bits(1)` conversion utility between masks and bit lists.
- **Important symbols/config:** Modes `--mask/--grouped-mask/--binary/--expand/--list`; width controls `--width`, `--fail-width`; bitwise prefixes `& ^ ~ |`.
- **Dependencies:** Includes shared man fragments (`help-version`, bugreport/footer).
- **Integration role:** Documents a newer util-linux tool (2024) with cpuset-like semantics.
- **Risks:** Width truncation default can surprise users unless `--fail-width` is used.
- **Study notes:** Grouped mask input (leading comma) and range compression are key parsing behaviors to test.

## `sources/base-system/util-linux/text-utils/bits.c`
- **Purpose:** Implements parsing/combining bit sets and printing in multiple output encodings.
- **Important symbols/config:** `parse_mask_or_list()`, `print_bits()`, `enum output_mode`, `--width` capped at `128*1024`, stdin line ingestion via `ul_strv`.
- **Dependencies:** util-linux helpers `cpuset.h`/`cpumask_parse`/`cpulist_parse`, `strutils`, `strv`, `xalloc`, i18n/usage helpers.
- **Integration role:** Standalone executable built with `libcommon.la`; behavior mirrors manpage modes and operators.
- **Risks:** Large-width operations allocate sizable cpusets; grouped/binary formatting paths rely on careful index arithmetic.
- **Study notes:** Bitwise operator handling is incremental over accumulated result; `~` clears only bits set in current operand.

## `sources/base-system/util-linux/text-utils/col.1.adoc`
- **Purpose:** Defines `col(1)` behavior for reverse/half line-feed filtering and spacing normalization.
- **Important symbols/config:** Options `-b -f -h -l -p -x`; recognized control sequences table.
- **Dependencies:** Shared man include fragments.
- **Integration role:** Legacy UNIX text filter documentation (SUSv2 mention).
- **Risks:** Pass-through vs filtering control sequences (`-p`) materially changes output safety/compatibility.
- **Study notes:** Notes section is operationally important; not just historical context.

## `sources/base-system/util-linux/text-utils/col.c`
- **Purpose:** Legacy `col` engine for reflowing overstruck/half-line terminal text.
- **Important symbols/config:** Core structs `col_char`, `col_line`, `col_ctl`, `col_lines`; `flush_line`, `update_cur_line`, `handle_not_graphic`, `parse_options`.
- **Dependencies:** wide-char APIs (`getwchar`, `wcwidth`), util-linux option exclusivity (`err_exclusive_options`), i18n/alloc utilities.
- **Integration role:** Backward-compatibility utility (explicitly marked deprecated/maintenance mode).
- **Risks:** Complex mutable line-buffer graph with backtracking/flush windows; hard-to-reason edge cases around half-lines and previously flushed data.
- **Study notes:** O(n) stable column sort for out-of-order writes is central to correctness.

## `sources/base-system/util-linux/text-utils/colcrt.1.adoc`
- **Purpose:** Documents `colcrt(1)` CRT-oriented nroff filter behavior.
- **Important symbols/config:** `-`/`--no-underlining`, `-2`/`--half-lines`; 132-column and overstrike limitations noted in BUGS.
- **Dependencies:** Shared man includes.
- **Integration role:** Legacy preview tool docs for old formatting pipelines.
- **Risks:** Explicit documented limits (line length, backup depth, overstriking loss).
- **Study notes:** Historical workflow (`tbl | nroff | colcrt | more`) explains intended use.

## `sources/base-system/util-linux/text-utils/colcrt.c`
- **Purpose:** Implements `colcrt` translation of nroff control flows into printable CRT output.
- **Important symbols/config:** `OUTPUT_COLS=132`, `struct colcrt_control`, `output_lines()`, `rubchars()`, `colcrt()`, special lonely `-` argument handling.
- **Dependencies:** wide-char output/input (`fgetwc_or_err`), util-linux i18n/common helpers.
- **Integration role:** Single-pass formatter per file/stdin with optional underlining suppression and half-line behavior.
- **Risks:** Hard-coded width and manual cursor-state emulation can drop/reshape content unexpectedly.
- **Study notes:** ESC `7/8` handling is implemented as destructive “rub” in buffered lines, not full terminal emulation.

## `sources/base-system/util-linux/text-utils/colrm.1.adoc`
- **Purpose:** Describes column-range removal from stdin lines.
- **Important symbols/config:** Positional args `first [last]`, 1-based columns.
- **Dependencies:** Shared man includes.
- **Integration role:** Simple line filter doc matching BSD behavior.
- **Risks:** Column semantics depend on character display width, not bytes.
- **Study notes:** No rich options beyond help/version; behavior is argument-driven.

## `sources/base-system/util-linux/text-utils/colrm.c`
- **Purpose:** Removes selected display columns while preserving line flow.
- **Important symbols/config:** `process_input(first,last)` with tab/backspace/wcwidth-aware cursor tracking.
- **Dependencies:** wide-char input/output, util-linux parse helpers (`strtoul_or_err`), i18n.
- **Integration role:** Lightweight stream filter utility in `text-utils`.
- **Risks:** Mixed control characters and multibyte widths can produce non-intuitive padding behavior.
- **Study notes:** Three-phase logic: copy prefix, drop range, copy suffix with optional space compensation.

## `sources/base-system/util-linux/text-utils/column.1.adoc`
- **Purpose:** Full user specification for `column(1)` including table, JSON, tree, wrapping, color.
- **Important symbols/config:** Core modes (fill-cols/fill-rows/table), many `--table-*` selectors, column addressing syntax (`names`, indices, `0`, `-1`, ranges).
- **Dependencies:** Includes colors/env man fragments.
- **Integration role:** High-surface CLI contract for one of the most feature-rich text-utils tools.
- **Risks:** Option interactions are dense; behavior changes across versions are documented in BUGS/HISTORY notes.
- **Study notes:** JSON mode requires explicit column names/definitions; key compatibility constraint.

## `sources/base-system/util-linux/text-utils/column.c`
- **Purpose:** Implements column formatting engine, including table mode via libsmartcols.
- **Important symbols/config:** `struct column_control`, mode enum, ANSI-width parser (`ansi_esc_width`), `read_input`, `init_table`, `modify_table`, tree creation/reorder, fill algorithms.
- **Dependencies:** `libsmartcols`, `libtcolors`/`colors.h`, `mbsalign`, util-linux `strv`, option exclusivity helpers.
- **Integration role:** Bridges raw text tokenization with advanced tabular rendering/JSON/tree/color output.
- **Risks:** Complex option matrix and mutable table post-processing increase regression risk; ANSI escape width handling is subtle.
- **Study notes:** `--wrap-separator` is implemented by rewriting cell data with NUL separators and wrapzero callback.

## `sources/base-system/util-linux/text-utils/hexdump-conv.c`
- **Purpose:** Helper conversions for `%_c` and `%_u` custom hexdump formats.
- **Important symbols/config:** `conv_c()`, `conv_u()`, control-char mapping tables and octal escape rendering.
- **Dependencies:** `hexdump.h`, `xalloc`.
- **Integration role:** Print-unit handlers called by display engine.
- **Risks:** Formatting behavior depends on `pr->fmt`/`cchar` mutation conventions.
- **Study notes:** `conv_c` switches format type between char/string dynamically.

## `sources/base-system/util-linux/text-utils/hexdump-display.c`
- **Purpose:** Runtime display engine: input block reading, duplicate-line squeezing, print-unit execution, optional sparse optimization.
- **Important symbols/config:** `display()`, `get()`, `print()`, globals `address/eaddress/vflag`; Linux FIEMAP helpers (`init_fiemap`, `check_hole`).
- **Dependencies:** parser-built format structures (`hexdump_fs/fu/pr`), util-linux colors, Linux `FS_IOC_FIEMAP` when available.
- **Integration role:** Core execution path from parsed format rules to final output.
- **Risks:** Stateful static globals and multi-file iteration make correctness sensitive; FIEMAP skip heuristics only apply in specific duplicate-zero contexts.
- **Study notes:** `*` compression logic is in `get()`, not in top-level `display()` loop.

## `sources/base-system/util-linux/text-utils/hexdump-parse.c`
- **Purpose:** Parses format strings/files and rewrites them into executable print units.
- **Important symbols/config:** `add_fmt`, `addfile`, `block_size`, `rewrite_rules`, `color_fmt`, `escape`, global `endfu`.
- **Dependencies:** util-linux list macros, colors API, numeric/string parsers.
- **Integration role:** Compiler-like front-end for hexdump’s mini-format language.
- **Risks:** Pointer-heavy parsing and in-place string surgery are error-prone; malformed format diagnostics are critical.
- **Study notes:** Supports `_a/_A/_c/_p/_u` extensions and `_L[...]` conditional color annotations.

## `sources/base-system/util-linux/text-utils/hexdump.1.adoc`
- **Purpose:** User/reference spec for CLI options, format language, conversions, color units, and semantics.
- **Important symbols/config:** Standard presets (`-b/-c/-C/-d/-o/-x/-X`), `-e/-f`, `-n/-s`, `-v`, color `_L[...]` grammar.
- **Dependencies:** Shared man includes for colors/help/footer.
- **Integration role:** Authoritative behavioral contract for parser/display modules.
- **Risks:** Endianness caveat for multi-byte formats is easy to miss.
- **Study notes:** Format-block sizing and repetition rewrite rules documented here match implementation in `hexdump-parse.c`.

## `sources/base-system/util-linux/text-utils/hexdump.c`
- **Purpose:** CLI entrypoint: option parsing, default format setup, pipeline orchestration.
- **Important symbols/config:** `parse_args`, default format strings, `colors_init("hexdump")`, main sequence (`block_size` → `rewrite_rules` → `next` → `display`).
- **Dependencies:** parser/display modules, util-linux i18n/colors/alloc helpers.
- **Integration role:** Binds user flags to parser state and runtime execution.
- **Risks:** Multiple preset formats can stack if user combines options; behavior intentional but easy to misunderstand.
- **Study notes:** Invocation name `hd` implies canonical `-C` style default.

## `sources/base-system/util-linux/text-utils/hexdump.h`
- **Purpose:** Shared data model and public function declarations for hexdump modules.
- **Important symbols/config:** `hexdump`, `hexdump_fs/fu/pr/clr`, flag enums (`F_*`, `vflag`), sparse-file FIEMAP fields.
- **Dependencies:** util-linux `c.h`, `list.h`.
- **Integration role:** Contract layer across parse/display/main/conv compilation units.
- **Risks:** Struct coupling is tight; changes require coordinated updates across all modules.
- **Study notes:** `hexdump_pr` holds both parsed format and runtime color/no-space mutation state.

## `sources/base-system/util-linux/text-utils/line.1.adoc`
- **Purpose:** Documents minimal `line(1)` behavior (read one line, always output newline).
- **Important symbols/config:** EOF/read error exits with status 1.
- **Dependencies:** shared help/version and footer includes.
- **Integration role:** Legacy tiny helper command docs.
- **Risks:** Tool intentionally minimal; script expectations around status/newline should be explicit.
- **Study notes:** Public-domain provenance noted.

## `sources/base-system/util-linux/text-utils/line.c`
- **Purpose:** Implements deprecated single-line reader from stdin to stdout.
- **Important symbols/config:** unbuffered stdin (`setvbuf _IONBF`), wide-char loop until newline/EOF, status handling.
- **Dependencies:** util-linux common/i18n/widechar/closestream.
- **Integration role:** Backward-compat utility kept for compatibility.
- **Risks:** Deprecated maintenance policy limits non-critical improvements.
- **Study notes:** Always emits trailing newline even on EOF/error.

## `sources/base-system/util-linux/text-utils/meson.build`
- **Purpose:** Meson source/manifest lists for `text-utils` targets.
- **Important symbols/config:** `*_sources` and `*_manadocs` arrays for bits/col/colcrt/colrm/rev/column/line/pg/ul/more/hexdump.
- **Dependencies:** Meson `files()` declarations only (linking done elsewhere).
- **Integration role:** Parallel build-system counterpart to `Makemodule.am`.
- **Risks:** Source-list drift between Meson and Autotools can cause build inconsistencies.
- **Study notes:** `hexdump.h` included in source list for dependency tracking.

## `sources/base-system/util-linux/text-utils/more.1.adoc`
- **Purpose:** User guide for `more(1)` paging behavior, commands, and environment.
- **Important symbols/config:** options, interactive command set, secure mode (`MORESECURE`/`PAGERSECURE`), `MORE_SHELL_LINES`.
- **Dependencies:** shared man includes.
- **Integration role:** Contract for a large interactive pager implementation.
- **Risks:** Behavior is intentionally “primitive”; users may assume `less`-like semantics that are absent.
- **Study notes:** Security section is important because shell/editor escapes are conditional.

## `sources/base-system/util-linux/text-utils/more.c`
- **Purpose:** Full-screen pager implementation with terminfo, signals, command parser, search, shell/editor hooks.
- **Important symbols/config:** huge `more_control` state struct, `more_key_command`, `screen`, `search`, `run_shell`, `execute_editor`, `more_poll` (poll + signalfd).
- **Dependencies:** terminfo (`term.h`), optional `libmagic`, regex, util-linux env/default-shell/widechar helpers.
- **Integration role:** `/bin/more` interactive engine; also testable with `TEST_PROGRAM`.
- **Risks:** Very stateful and signal-driven; stdin/stderr multiplexing, terminal mode transitions, and command security paths are high-regression areas.
- **Study notes:** Recent security-related additions (2025) enforce secure mode for `!` and `v`; verify with environment-based tests.

## `sources/base-system/util-linux/text-utils/pg.1.adoc`
- **Purpose:** Documentation for `pg(1)` pagewise browser, options, commands, and environment.
- **Important symbols/config:** startup `+line`/`+/pattern/`, interactive command grammar, shell escape control `-r`.
- **Dependencies:** shared includes for help/footer.
- **Integration role:** Manpage for pager sibling (`pg.c` implementation not in this work item).
- **Risks:** Command set complexity plus pipe buffering semantics can surprise users.
- **Study notes:** Since source code is not included here, treat this section as interface-only evidence.

