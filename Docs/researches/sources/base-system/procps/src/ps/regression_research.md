# Research: sources/base-system/procps/src/ps/regression

Source group: `group-004388-eaf4a91230a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [COPYING](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/COPYING)
- Purpose: Repository-local license text (GNU Library GPL v2, June 1991; historical LGPL naming) governing copying/modification/distribution.
- Important terms/configuration: Distinguishes “work based on the Library” vs “work that uses the Library”; allows linking under conditions in §6; strong source/object redistribution obligations; no-warranty clauses.
- Dependencies/integration role: Legal contract for the `ps` sources and downstream redistributors; not runtime code.
- Risks: Potential license interpretation confusion because code headers mention “LGPL 2.1+” while this file is LGPL/GPL-library-v2-era text; packaging/compliance teams should verify canonical project licensing.
- Study notes: Treat as compliance baseline when auditing distribution, static linking, and source-offer requirements.

### [HACKING](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/HACKING)
- Purpose: Maintainer guide describing `ps` architecture, parsing flow, and compatibility constraints (Unix98 + historical Linux/BSD/SysV behavior).
- Important symbols/configuration: `parser.c` mixed parse fallback, `PER_FORCE_BSD`, ambiguous `O` handling in `sortformat.c`, format flag switch logic.
- Dependencies/integration role: Maps core modules (`display.c`, `output.c`, `select.c`, `sortformat.c`, `../proc/*`) and expected regression workflow.
- Risks: “Do not fix casually” warning is real; small behavior changes can break standards/personality compatibility.
- Study notes: Read before touching parser/format logic; it explains why seemingly odd branches exist.

### [common.h](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/common.h)
- Purpose: Central shared header for `ps` globals, flags, structs, and the `<pids>` integration shim.
- Important symbols/configuration: `proc_t` redefined to `struct pids_stack`; `PIDSITEMS`; `rSv/chkREL/setREL*` macros; many global flags (`PER_*`, `TF_*`, `FF_*`, `FM_*`, `CF_*`); core structs (`selection_node`, `format_node`, `sort_node`, `format_struct`).
- Dependencies: `nls.h`, `meminfo.h`, `misc.h`, `pids.h`, `stat.h`; consumed by nearly every `ps/*.c`.
- Integration role: Defines ABI-like contracts between parser, selector, formatter, and output pipeline.
- Risks: Heavy macro indirection can hide side effects; global-state coupling is high; `PIDSITEMS` sizing is a manual compromise.
- Study notes: Understand `setREL*` pattern first; it is key to lazy field registration for procps `<pids>` fetches.

### [display.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/display.c)
- Purpose: Main execution/display driver (`main`), signal handling, fetch mode selection, sorting/forest rendering orchestration.
- Important symbols/configuration: `signal_handler`, `lists_and_needs`, `simple_spew`, `fancy_spew`, `prep_forest_sort`, `show_tree`, `arg_check_conflicts`, `finalize_stacks`.
- Dependencies: `common.h` globals + procps APIs (`procps_pids_reap/select/sort/reset/unref`), `output.c` entrypoints (`show_one_proc`, `pr_nop`).
- Integration role: Connects parse results to data acquisition and final rendering; enforces option conflict rules (`-q` constraints).
- Risks: Tree recursion/prefix handling and dual proc/task formatting are fragile; signal handler uses non-reentrant logging intentionally before `_exit`.
- Study notes: `finalize_stacks()` is crucial: it pre-registers mandatory and format/sort-required fields before reap/sort.

### [global.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/global.c)
- Purpose: Owns global mutable state, environment/personality initialization, screen sizing, and procps context setup/reset.
- Important symbols/configuration: global vars (`format_list`, `selection_list`, `personality`, dimensions, flags), `set_screen_size`, `set_personality`, `reset_global`, `self_info`.
- Dependencies: libc env/ioctl/stat APIs; procps `<pids>` context lifecycle (`procps_pids_new/reset`, `fatal_proc_unmounted`).
- Integration role: Called before parse and on parse fallback; provides deterministic reinit for second-pass BSD parse.
- Risks: Extensive globals + sentinel initial values (`0xdeadbeef`) mean misuse can surface late; personality jump-table logic is subtle and environment-dependent.
- Study notes: Personality selection (`PS_PERSONALITY`, `CMD_ENV`, `I_WANT_A_BROKEN_PS`) materially changes parser defaults and output macros.

### [help.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/help.c)
- Purpose: Generates localized help text and topic-specific sections for `ps --help`.
- Important symbols/configuration: `parse_help_opt`, `help_tab` pairs (word/abbrev), `do_help`; translation notes explicitly indicate behavior-changing strings.
- Dependencies: `common.h` globals (`myname`, `the_word_help`); gettext `_()`.
- Integration role: Parser delegates here for `--help`; exits immediately with success/failure code.
- Risks: i18n strings are not only UI; translator choices affect CLI parsing tokens and abbreviations.
- Study notes: Keep abbreviations unique per locale; behavior regressions can come from translation updates.

### [output.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/output.c)
- Purpose: Core formatting/printing engine for process fields, including field registry, render functions, macros, sort/alias lookup, and row emission.
- Important symbols/configuration: `format_array`, `macro_array`, `aix_array`, `shortsort_array`; numerous `pr_*` functions; `show_one_proc`; `init_output`; width control via `CF_*`, `max_rightward/max_leftward`, `active_cols`.
- Dependencies: procps data providers (`stat`, `meminfo`, `<pids>` values), locale/wide-char APIs, optional SELinux (`dlopen`), mmap/guard-page logic.
- Integration role: Converts abstract format specs into concrete columns and text, used by parser/sortformat/display.
- Risks: Very high complexity; alignment logic is sensitive; many legacy/placeholder fields are intentionally `pr_nop`; bsearch requires arrays remain sorted by key.
- Study notes: Two-phase printer functions (`outbuf==NULL` path registers dependencies) are central to stack finalization correctness.

### [parser.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/parser.c)
- Purpose: Multi-dialect option parser (SysV, BSD, GNU long options) with fallback/retry strategy and trailing PID syntax support.
- Important symbols/configuration: `arg_type`, `parse_all_options`, `parse_sysv_option`, `parse_bsd_option`, `parse_gnu_option`, `thread_option_check`, `arg_parse`.
- Dependencies: selection parsers (`parse_uid/gid/pid/tty/cmd`), deferred format/sort pipeline (`defer_sf_option`, `process_sf_options`), `select_setup`, globals/personality flags.
- Integration role: Produces canonical internal state (selection list, format/sort flags, thread/forest modes, dimensions) consumed by display/output.
- Risks: Ambiguous option semantics and fallback reset flow are easy to break; many options terminate parse early after consuming list args.
- Study notes: The “try SysV then full reset then try BSD” path is intentional compatibility behavior, not an error-handling smell.

### [regression](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/regression)
- Purpose: Manual regression checklist focused on formatting width, old/new option parity, and known edge cases.
- Important symbols/configuration: Explicit command scenarios around right-edge clipping, repeated columns, `CMD_ENV=old`, `-X/X`, and invalid mixed flags.
- Dependencies/integration role: Human test guidance for validating parser+formatter behavior after changes.
- Risks: Not automated; coverage depends on maintainer discipline and runtime context (terminal width, user privileges).
- Study notes: Useful as smoke tests when touching alignment, personality defaults, or BSD/SysV parsing.

### [select.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/src/ps/select.c)
- Purpose: Process acceptance logic (simple flags + explicit list filters + negation).
- Important symbols/configuration: `select_setup`, `simple_accept`, `proc_was_listed`, `want_this_proc`; simple flags `select_my_euid/select_my_tty/select_running/select_no_leader/select_has_tty`.
- Dependencies: `common.h` globals (`simple_select`, `selection_list`, `all_processes`, `negate_selection`, `personality`) and `rSv(...)` field accessors.
- Integration role: Called in display loops to gate each fetched process/task before printing/sorting-related handling.
- Risks: Global-state interaction is dense; special command-name matching (15-char truncation handling) can surprise if changed.
- Study notes: `want_this_proc` ordering matters: all-process bypass, simple/default select, explicit lists, then `running_only` and negation.

