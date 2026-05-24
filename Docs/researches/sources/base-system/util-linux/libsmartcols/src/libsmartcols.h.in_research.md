# Research: sources/base-system/util-linux/libsmartcols/src/libsmartcols.h.in

Source group: `group-009269-dd2fd3a3debf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/libsmartcols/src/.gitignore`
- **Purpose:** Ignores generated parser/scanner and generated public header artifacts in this subdir.
- **Important entries:** `libsmartcols.h`, `filter-parser.[ch]`, `filter-scanner.[ch]`.
- **Integration role:** Aligns with build rules that generate these from `.in/.y/.l` files.
- **Risk:** Accidentally tracking generated files can cause noisy diffs and build reproducibility confusion.
- **Study note:** Cross-check with `Makemodule.am` `BUILT_SOURCES` and `EXTRA_DIST` behavior.

## `sources/base-system/util-linux/libsmartcols/src/Makemodule.am`
- **Purpose:** Automake module for building/installing `libsmartcols.la`, public headers, and generated parser/lexer sources.
- **Important config/symbols:** `nodist_smartcolsinc_HEADERS`, `libsmartcols_la_SOURCES`, `BUILT_SOURCES`, `SCOLS_YACC_*`, `SCOLS_LEX_*`, `HAVE_VSCRIPT`, `LIBSMARTCOLS_VERSION_INFO`.
- **Dependencies:** Bison/Flex with reentrant/thread-safe features; `libcommon.la`; symbol version script `libsmartcols.sym`.
- **Integration role:** Defines codegen pipeline (`filter-parser.y`, `filter-scanner.l`), shared library link flags, and install/uninstall hooks for `.so` relocation.
- **Risks:** Toolchain mismatch (old bison/flex), stale stamp files, and install hook symlink errors across `usrlib_execdir` vs `libdir`.
- **Study note:** Compare with Meson setup; Automake includes full parser generation logic, Meson snippet shown only header generation.

## `sources/base-system/util-linux/libsmartcols/src/calculate.c`
- **Purpose:** Core column width calculation and terminal-fit resizing logic (`__scols_calculate`).
- **Important symbols:** `count_column_width`, `count_column_deviation`, `reduce_column` stage machine, `reduce_to_68`, `cmp_deviation/cmp_seqnum`.
- **Dependencies:** Internal cursor/buffer path (`__cursor_to_buffer`), multibyte width helpers (`mbs_*`), table/column flags (`TRUNC`, `WRAP`, `NOEXTREMES`, `TREE`, `MAXOUT`, `NOWRAP`), group state (`grpset_size`).
- **Integration role:** Runs before human-format printing to set final `cl->width`; drives truncation/hide behavior and expand-to-fit policies.
- **Risks:** Manual `sqrtroot()` convergence style, many heuristic stages (can be hard to reason about regressions), behavior sensitivity to terminal width/encoding.
- **Study note:** Read together with `print.c` because wrapping/truncation and width decisions are split across calculate/print phases.

## `sources/base-system/util-linux/libsmartcols/src/cell.c`
- **Purpose:** Cell lifecycle and content API (data/color/URI/flags/userdata).
- **Important symbols:** `scols_cell_set_data`, `scols_cell_refer_data`, `scols_cell_refer_memory`, `scols_cell_copy_content`, `scols_cell_set_color`, `scols_cell_set_uri`.
- **Dependencies:** `strdup_to_struct_member`, color helpers (`color_is_sequence`, `color_get_sequence`), ownership conventions with lines.
- **Integration role:** Fundamental storage unit used by lines, columns (headers), and printing/filter logic.
- **Risks:** `refer_*` APIs transfer ownership to cell; caller must not reuse/free memory afterward. `datasiz` semantics matter for non-NUL data.
- **Study note:** URI and `no_uri` flags interact later in `print.c` hyperlink emission.

## `sources/base-system/util-linux/libsmartcols/src/column.c`
- **Purpose:** Column object API: metadata, flags, width hints, wrapping, type metadata, comparators, URI/color/header behavior.
- **Important symbols:** `scols_column_set_flags`, `scols_column_set_properties`, wrap APIs (`set_wrapfunc`, `next_wrap`, `move_wrap`), data typing (`set_data_type`, `set_json_type`), shellvar conversion.
- **Dependencies:** table linkage (`cl->table`), multibyte helpers, option parser (`ul_optstr_next`), internal wrap buffer state.
- **Integration role:** Central policy surface for print/calc/filter subsystems (layout flags, JSON typing, filter casting hints).
- **Risks:** `scols_column_set_data_type` lacks null-check (direct assignment/return), option parsing silently ignores unknown tokens, wrap state is mutable and order-dependent.
- **Study note:** `set_properties` is a high-leverage entrypoint for CLI-driven configuration.

## `sources/base-system/util-linux/libsmartcols/src/filter-expr.c`
- **Purpose:** Expression AST node creation, dump, datatype inference, and evaluation for filters.
- **Important symbols:** `filter_new_expr`, `filter_eval_expr`, `guess_expr_datatype`, `cast_node`.
- **Dependencies:** filter param casting/comparison (`filter_cast_param`, `filter_compare_params`), holder detection.
- **Integration role:** Executes boolean/comparison logic over per-line data during `scols_line_apply_filter`.
- **Risks:** Datatype inference is heuristic (holder-vs-literal preference); wrong inferred type can alter compare semantics.
- **Study note:** Short-circuit behavior exists for AND/OR/NOT; compare ops cast both sides first.

## `sources/base-system/util-linux/libsmartcols/src/filter-param.c`
- **Purpose:** Filter parameter node implementation: storage, holder resolution, casting, regex compile, counter math support.
- **Important symbols:** `filter_new_param`, `fetch_holder_data`, `filter_cast_param`, `filter_compare_params`, `scols_filter_assign_column`, `scols_filter_next_holder`.
- **Dependencies:** regex (`regcomp/regexec`), number parsing helpers (`ul_strtou64`, `ul_strtold`, `strtosize` via scanner path), column data/datafunc callbacks.
- **Integration role:** Bridges parsed expression tokens to runtime line/column values and typed comparisons; also powers counters.
- **Risks:** Stateful `fetched`/`empty` behavior per line requires resets (`filter_param_reset_holder`); type casting edge cases (string->number/float/bool) can error.
- **Study note:** Holder params start as `SCOLS_DATA_NONE` and get concrete type from column `data_type` or `json_type`.

## `sources/base-system/util-linux/libsmartcols/src/filter-parser.y`
- **Purpose:** Bison grammar for filter expressions.
- **Important symbols/tokens:** logical/comparison/regex operators (`T_AND`, `T_OR`, `T_EQ`, `T_REG`, etc.), `param` and `expr` productions, `%destructor` cleanup.
- **Dependencies:** scanner tokens from `filter-scanner.l`, node constructors (`filter_new_expr`, `filter_new_param`), regex precompile hook for `=~`/`!~`.
- **Integration role:** Produces `fltr->root` AST consumed by evaluation code.
- **Risks:** Parse errors routed into `fltr->errmsg`; grammar precedence choices directly affect expression interpretation.
- **Study note:** Parser configured reentrant/pure and passes `libscols_filter*` through parse context.

## `sources/base-system/util-linux/libsmartcols/src/filter-scanner.l`
- **Purpose:** Flex lexer for filter language.
- **Important rules:** identifiers (`id`), integer/float/size suffix numbers, quoted strings, operator keywords/symbols, boolean tokens.
- **Dependencies:** parser token defs, `strtosize`, `yyerror` for token-level diagnostics.
- **Integration role:** Feeds typed semantic values into Bison parser.
- **Risks:** Holder charset is permissive (`[a-zA-Z_.%:/\-0-9]*` after first char), which may surprise users; number overflow/suffix parse failures map to `T_INVALID_NUMBER`.
- **Study note:** `%option reentrant bison-bridge` matches thread-safe parser design in build comments.

## `sources/base-system/util-linux/libsmartcols/src/filter.c`
- **Purpose:** Filter object lifecycle, parse entrypoint, AST node refcount dispatch, line-apply flow, counter management.
- **Important symbols:** `scols_new_filter`, `scols_filter_parse_string`, `scols_line_apply_filter`, `scols_filter_set_filler_cb`, counter APIs.
- **Dependencies:** parser/scanner generated interfaces, param/expr evaluators, list iteration utilities.
- **Integration role:** Public filter API used by applications to parse expressions, bind holders, evaluate lines, and compute aggregates.
- **Risks:** `ct->filter` intentionally not refcounted in counter objects; user must respect object lifetimes.
- **Study note:** Empty filter matches all lines (`res=1`).

## `sources/base-system/util-linux/libsmartcols/src/grouping.c`
- **Purpose:** Grouping subsystem for M:N line relations and group chart state tracking for tree output.
- **Important symbols:** `scols_table_group_lines`, `scols_line_link_group`, `scols_groups_update_grpset`, `scols_groups_fix_members_order`, group state machine (`SCOLS_GSTATE_*`).
- **Dependencies:** line/tree iterators, group list bookkeeping, print-time grpset usage.
- **Integration role:** Supplies metadata and per-line state transitions consumed by group ASCII-art rendering in `print.c`.
- **Risks:** Complex state invariants use `abort()` on impossible transitions; malformed relationship updates can hard-fail process.
- **Study note:** `grpset` allocation/growth and prepend behavior are crucial for visual layout stability.

## `sources/base-system/util-linux/libsmartcols/src/init.c`
- **Purpose:** Initializes debug mask for libsmartcols.
- **Important symbols:** `scols_init_debug`, debug mask names (`SCOLS_DEBUG_*` categories).
- **Dependencies:** util-linux debug macros/env parsing.
- **Integration role:** Enables subsystem-specific diagnostics across library internals.
- **Risks:** One-time init semantics; later attempts to change mask have no effect.
- **Study note:** `LIBSMARTCOLS_DEBUG` env var can drive runtime tracing without code changes.

## `sources/base-system/util-linux/libsmartcols/src/iter.c`
- **Purpose:** Generic iterator allocation/reset/accessors used across table/line/filter list traversal.
- **Important symbols:** `scols_new_iter`, `scols_free_iter`, `scols_reset_iter`, `scols_iter_get_direction`.
- **Dependencies:** private iterator struct/macros in `smartcolsP.h`.
- **Integration role:** Shared traversal primitive for columns, lines, children, params, counters.
- **Risks:** Caller-managed lifecycle; incorrect reset/direction can cause subtle traversal bugs.
- **Study note:** Direction constants are public (`SCOLS_ITER_FORWARD/BACKWARD`).

## `sources/base-system/util-linux/libsmartcols/src/libsmartcols.h.in`
- **Purpose:** Public API header template for libsmartcols, configured to generated `libsmartcols.h`.
- **Important configuration/symbols:** version macro, public structs forward declarations, flags/types enums, full exported function prototypes.
- **Dependencies:** generated by build system (`@LIBSMARTCOLS_VERSION@` substitution).
- **Integration role:** ABI contract for consumers; aligns with symbol version map.
- **Risks:** Enum/name typo persisted in API (`__SCOLS_NCOUNTES`) becomes part of external interface.
- **Study note:** New features are version-tagged in comments (`Since: ...`) and mirrored in `libsmartcols.sym`.

## `sources/base-system/util-linux/libsmartcols/src/libsmartcols.sym`
- **Purpose:** GNU ld version script controlling exported symbols and symbol-version namespaces (`SMARTCOLS_2.xx`).
- **Important symbols:** version blocks from `2.25` through `2.43`, `global` API entries, `local: *;`.
- **Dependencies:** linker support + build flags (`VSCRIPT_LDFLAGS` in Automake).
- **Integration role:** Maintains ABI compatibility while evolving API.
- **Risks:** Missing/incorrect entries can break runtime linking or hide intended APIs.
- **Study note:** Useful changelog for when each API became stable/exported.

## `sources/base-system/util-linux/libsmartcols/src/line.c`
- **Purpose:** Line object lifecycle, cell array management, parent/child tree relations, per-line data/color APIs.
- **Important symbols:** `scols_line_alloc_cells`, `scols_line_add_child/remove_child`, `scols_line_set_data/refer_data`, `scols_line_vprintf/sprintf`, `scols_copy_line`.
- **Dependencies:** cell APIs, group ref/unref hooks, list infrastructure.
- **Integration role:** Main row container connecting table, columns (by seqnum), and print/filter paths.
- **Risks:** Refcount and relationship ownership are non-trivial; misuse can leak or dangle references.
- **Study note:** `is_filled` marker is key for lazy filler callback behavior in filters.

## `sources/base-system/util-linux/libsmartcols/src/meson.build`
- **Purpose:** Meson rule to generate/install `libsmartcols.h` from `libsmartcols.h.in`.
- **Important config:** `configure_file(... install_dir: includedir/libsmartcols ...)`.
- **Dependencies:** Meson `defs` configuration data and `build_libsmartcols` option.
- **Integration role:** Meson-side equivalent of public header generation/install.
- **Risks:** This snippet only covers header generation; parser/lexer codegen must be handled elsewhere in Meson tree.
- **Study note:** Verify parity with Automake for full feature build.

## `sources/base-system/util-linux/libsmartcols/src/print-api.c`
- **Purpose:** Public print-facing APIs wrapping internal print engine (`range`, `to_string`, pre-calc, full print).
- **Important symbols:** `scols_table_print_range`, `scols_table_print_range_to_string`, `scols_table_calculate`, `scols_print_table`, `scols_print_table_to_string`.
- **Dependencies:** internal print init/cleanup and header/body functions; `open_memstream` optionality.
- **Integration role:** Stable API boundary for consumers that need stream or string output and optional pre-calculation.
- **Risks:** `scols_table_calculate` state invalid if table mutates afterward; non-`HAVE_OPEN_MEMSTREAM` builds return `-ENOSYS` for string APIs.
- **Study note:** `scols_table_calculate` marked as valid for next `scols_print_table()` flow, not range printing.

## `sources/base-system/util-linux/libsmartcols/src/print.c`
- **Purpose:** Internal rendering engine for human/raw/export/json formats, including tree/group ASCII art, wrapping, colors, hyperlinks.
- **Important symbols:** `__scols_initialize_printing`, `__cursor_to_buffer`, `print_data`, `print_line`, `__scols_print_header/title/table/tree/range`.
- **Dependencies:** width calc (`__scols_calculate`), wrap state from columns, group state/grpset, JSON writer, multibyte encoding helpers.
- **Integration role:** Converts table model into final output with terminal-aware formatting and feature flags.
- **Risks:** High complexity and stateful cursor/wrap behavior; regressions can appear as subtle alignment/wrapping/color issues.
- **Study note:** Output behavior differs significantly by format and flags (`maxout`, `minout`, `nowrap`, `noencoding`, JSON type modes).

## `sources/base-system/util-linux/libsmartcols/src/smartcolsP.h`
- **Purpose:** Private internal header defining structs, macros, inline helpers, and internal function contracts.
- **Important symbols/config:** internal layouts of `libscols_*` objects, iterator macros, group state enums, filter AST types, private helper prototypes.
- **Dependencies:** util-linux core headers (`c.h`, `list.h`, `strutils.h`, `jsonwrt.h`, `buffer.h`, etc.) plus public `libsmartcols.h`.
- **Integration role:** Shared internal contract across all libsmartcols source files.
- **Risks:** Any struct layout/inline change can ripple widely; tight coupling means refactors require whole-library audit.
- **Study note:** Useful map for ownership, refcount, and flag semantics not visible in public header.

## `sources/base-system/util-linux/libsmartcols/src/symbols.c`
- **Purpose:** Symbol-set object lifecycle and setters for tree/group/title/cell rendering glyphs.
- **Important symbols:** `scols_new/ref/unref_symbols`, `scols_symbols_set_*`, `scols_copy_symbols`.
- **Dependencies:** string duplication helper; consumed by print fallbacks/macros.
- **Integration role:** Customizes visual output without changing rendering logic.
- **Risks:** Padding/title assumptions are byte-oriented in places; multibyte padding support is limited per comments.
- **Study note:** Missing symbol fields are tolerated at render time via fallback macros in `print.c`.

