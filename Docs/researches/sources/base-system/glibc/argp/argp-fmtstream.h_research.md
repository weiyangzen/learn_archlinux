# Research: sources/base-system/glibc/argp/argp-fmtstream.h

Source group: `group-002207-7b8c4777c045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/argp/Makefile`
- **Purpose:** Build recipe for the `argp` subdir in glibc: exported headers, object routines, and tests.
- **Important symbols/config:** `headers` (`argp.h`, `bits/argp-ldbl.h`), `routines` list (core argp implementation units), `tests` list, per-file `CFLAGS` (`uses-callbacks`, `-fexceptions`), and test argv overrides (`bug-argp1-ARGS`, `bug-argp2-ARGS`).
- **Dependencies/integration:** Includes top-level `../Makeconfig` and `../Rules`; plugs `argp` into libc build/test harness.
- **Risks:** Special CFLAGS are correctness-critical (callbacks/exceptions paths); test arg strings are part of regression coverage assumptions.
- **Study notes:** Use this as the module index to locate implementation vs tests quickly.

## FILE: `sources/base-system/glibc/argp/Versions`
- **Purpose:** Symbol version script fragment for argp exports in `libc`.
- **Important symbols/config:** Under `GLIBC_2.1`, exports globals (`argp_err_exit_status`, `argp_program_*`) and APIs (`argp_error`, `argp_failure`, `argp_help`, `argp_parse`, `argp_state_help`, `argp_usage`).
- **Dependencies/integration:** Controls ABI visibility/compatibility for dynamic linking.
- **Risks:** Any symbol move/change here is ABI-sensitive.
- **Study notes:** Cross-check this file whenever changing externally visible argp names.

## FILE: `sources/base-system/glibc/argp/argp-ba.c`
- **Purpose:** Defines default global `argp_program_bug_address`.
- **Important symbols/config:** `const char *argp_program_bug_address;` (zero-initialized unless app sets it).
- **Dependencies/integration:** Read by help printer (`ARGP_HELP_BUG_ADDR` path).
- **Risks:** Global mutable-by-program state; shared-process semantics.
- **Study notes:** Minimal unit; semantic behavior is implemented in `argp-help.c`.

## FILE: `sources/base-system/glibc/argp/argp-eexst.c`
- **Purpose:** Defines default parse-error exit status.
- **Important symbols/config:** `error_t argp_err_exit_status = EX_USAGE;`.
- **Dependencies/integration:** Includes `<sysexits.h>` and `argp.h`; consumed by `__argp_state_help` exit-on-error flow.
- **Risks:** Platform differences in `EX_USAGE` availability/meaning if built outside libc-style env.
- **Study notes:** Central knob for default error exit code.

## FILE: `sources/base-system/glibc/argp/argp-fmtstream.c`
- **Purpose:** Internal formatted stream engine for wrapping/truncating help text when `linewrap.h` is unavailable.
- **Important symbols/config:** `__argp_make_fmtstream`, `__argp_fmtstream_free`, `__argp_fmtstream_update`, `__argp_fmtstream_ensure`, `__argp_fmtstream_printf`; constants `INIT_BUF_SIZE`, `PRINTF_SIZE_GUESS`; compile gate `ARGP_FMTSTREAM_USE_LINEWRAP`.
- **Dependencies/integration:** Used heavily by `argp-help.c`; libc-specific fast paths (`__fxprintf`, `_IO_fwide`, wide-char output) behind `_LIBC`.
- **Risks:** Complex in-place buffer edits (`memmove`/wrap logic) are bug-prone; margin arithmetic/sign handling (`point_col`, `wmargin`) is subtle; partial write handling is manual.
- **Study notes:** If debugging formatting defects, start from `__argp_fmtstream_update` state transitions (`point_offs`, `point_col`).

## FILE: `sources/base-system/glibc/argp/argp-fmtstream.h`
- **Purpose:** Internal argp formatting-stream API and inline helpers; wrapper over `line_wrap_stream` when available.
- **Important symbols/config:** `struct argp_fmtstream`, accessor/setter APIs, inline put/write/point helpers under `__OPTIMIZE__`, dual public/internal names (`argp_*` vs `__argp_*`).
- **Dependencies/integration:** Included by argp help/formatting units; conditionally includes `<linewrap.h>`.
- **Risks:** Dual implementation modes can diverge semantically; inline/extern linkage tricks are compiler-sensitive.
- **Study notes:** This header defines most formatting behavior contracts even when implementations are in `.c`.

## FILE: `sources/base-system/glibc/argp/argp-fs-xinl.c`
- **Purpose:** Emits real (non-inline) definitions for extern-inline fmtstream helpers.
- **Important symbols/config:** Forces inline emission with `#define __OPTIMIZE__ 1` and `ARGP_FS_EI`; includes `argp-fmtstream.h`.
- **Dependencies/integration:** Link-time companion to inline declarations in header.
- **Risks:** Relies on preprocessor/compiler behavior; fragile if inline model changes.
- **Study notes:** Standard glibc pattern for “extern inline + out-of-line fallback”.

## FILE: `sources/base-system/glibc/argp/argp-help.c`
- **Purpose:** Implements help/usage rendering, option list construction/sorting, and argp-aware error/failure reporting.
- **Important symbols/config:** `fill_in_uparams` parses `ARGP_HELP_FMT`; HOL model (`hol`, `hol_entry`, `hol_cluster`), sort/comparison logic, `_help`, `__argp_help`, `__argp_state_help`, `__argp_error(_internal)`, `__argp_failure(_internal)`.
- **Dependencies/integration:** Uses `argp.h`, `argp-fmtstream`, i18n (`dgettext`), libc/non-libc portability shims; consumes globals (`argp_program_bug_address`, `argp_err_exit_status`).
- **Risks:** Large, stateful formatter with many corner cases (aliases, hidden/doc options, child argp clustering); global `uparams` mutation is process-global and not obviously thread-safe; help filters can return allocated strings and must obey ownership protocol.
- **Study notes:** Best entry points: `_help` for output flow, `hol_entry_cmp` for ordering bugs, `argp_doc`/`filter_doc` for customization paths.

## FILE: `sources/base-system/glibc/argp/argp-namefrob.h`
- **Purpose:** Name remapping shim so argp sources can compile both inside glibc (`__foo`) and outside (`foo`).
- **Important symbols/config:** Extensive `#undef/#define` aliases for argp internals and libc-like helpers (`__strchrnul`, `__flockfile`, unlocked stdio fallbacks, etc.).
- **Dependencies/integration:** Included by core sources to normalize symbol names and missing API declarations.
- **Risks:** Macro remapping can hide symbol mismatches and complicate debugging; portability depends on many `HAVE_DECL_*` feature checks.
- **Study notes:** Essential when analyzing “same source, two build environments” behavior differences.

## FILE: `sources/base-system/glibc/argp/argp-parse.c`
- **Purpose:** Core hierarchical parser; merges argp trees into getopt tables and dispatches parse callbacks.
- **Important symbols/config:** Internal structs `group`, `parser`; conversion pipeline `calc_sizes`/`convert_options`/`parser_convert`; parse loop `parser_parse_next`; top API `__argp_parse`; built-in options (`--help`, `--usage`, `--version`, hidden `--program-name`, `--HANG`).
- **Dependencies/integration:** Built on reentrant getopt internals (`_getopt_long_r`, `_getopt_data`); integrates with `argp-help` via callbacks and globals (`argp_program_version*`).
- **Risks:** Encodes group id in high bits of long-option `val` (`USER_BITS` split), so key-space assumptions matter; complex lifecycle (`INIT/ARG/END/SUCCESS/FINI`) can expose callback misuse; parser state rewinding (`state.next`) is subtle.
- **Study notes:** For behavioral bugs, trace: table conversion -> getopt return -> `parser_parse_opt/arg` -> `parser_finalize`.

## FILE: `sources/base-system/glibc/argp/argp-pv.c`
- **Purpose:** Defines default `argp_program_version` global.
- **Important symbols/config:** `const char *argp_program_version;`.
- **Dependencies/integration:** Used by default `--version` handler in `argp-parse.c`.
- **Risks:** Global shared mutable convention.
- **Study notes:** Hook override precedence is in `argp_version_parser`.

## FILE: `sources/base-system/glibc/argp/argp-pvh.c`
- **Purpose:** Defines default version hook pointer.
- **Important symbols/config:** `void (*argp_program_version_hook)(FILE*, struct argp_state*);`.
- **Dependencies/integration:** Checked before `argp_program_version` string in version option handling.
- **Risks:** Callback ABI and caller expectations must match exactly.
- **Study notes:** Preferred extension point for dynamic/version-rich output.

## FILE: `sources/base-system/glibc/argp/argp-test.c`
- **Purpose:** Comprehensive sample/regression-style exerciser for argp features.
- **Important symbols/config:** Nested argp (`sub_argp` child), aliases, option docs/groups, optional args, help filters (`help_filter`, `sub_help_filter`), runtime doc interpolation via `xasprintf`.
- **Dependencies/integration:** Uses glibc test support helpers and `argp_parse`.
- **Risks:** Not deterministic output in parts (`time`, `random` defaults) unless controlled by harness expectations.
- **Study notes:** Good reference for practical callback semantics and help-filter customization.

## FILE: `sources/base-system/glibc/argp/argp-xinl.c`
- **Purpose:** Out-of-line definitions for extern inline routines from `argp.h` (libc build).
- **Important symbols/config:** `__argp_usage`, `__option_is_short`, `__option_is_end` plus weak aliases.
- **Dependencies/integration:** Activated under `_LIBC`; complements inline definitions in header.
- **Risks:** Inline/out-of-line divergence if header logic changes.
- **Study notes:** Tiny but ABI-relevant for symbol availability.

## FILE: `sources/base-system/glibc/argp/argp.h`
- **Purpose:** Public API contract for hierarchical argument parsing.
- **Important symbols/config:** Core structs (`argp_option`, `argp`, `argp_child`, `argp_state`), option/help flags, callback key protocol (`ARGP_KEY_*`), global control vars (`argp_program_*`, `argp_err_exit_status`), function APIs (`argp_parse`, `argp_help`, `argp_error`, etc.), extern inline helpers.
- **Dependencies/integration:** Bridges user programs with `argp-parse` and `argp-help`; includes long-double redirect support via `bits/argp-ldbl.h`.
- **Risks:** ABI-stable header; changing flags/key semantics is high-impact; callback contract complexity can cause app-level misuse.
- **Study notes:** Read alongside `argp-parse.c` to map each `ARGP_KEY_*` to actual dispatch order.

## FILE: `sources/base-system/glibc/argp/bug-argp1.c`
- **Purpose:** Regression test for handling `OPTION_DOC` entries with printable keys and `--help`.
- **Important symbols/config:** Two doc-only entries (`'a'`, `'b'`), simple `argp_parse` invocation under test harness.
- **Dependencies/integration:** Uses `test-skeleton.c` and Makefile arg override `-- --help`.
- **Risks:** Guards against crashes/incorrect treatment of doc-only pseudo-options.
- **Study notes:** Minimal repro-oriented test, useful for formatter/parser boundary bugs.

## FILE: `sources/base-system/glibc/argp/bug-argp2.c`
- **Purpose:** Regression test for alias option dispatch correctness.
- **Important symbols/config:** `--dstaddr` (`'d'`) with alias `--peer` (`'p'`), counter expecting 4 callbacks from provided argv sequence.
- **Dependencies/integration:** Harness-driven args from Makefile.
- **Risks:** Verifies alias mapping doesn’t drop or misroute events.
- **Study notes:** Good sanity check for `convert_options`/alias handling in merged option tables.

## FILE: `sources/base-system/glibc/argp/tst-argp1.c`
- **Purpose:** Stress-style help-generation test with many long docs/options.
- **Important symbols/config:** Large `test_options` with multiple prose blocks and custom numeric keys; runs `argp_parse(... "--help")`.
- **Dependencies/integration:** Exercises long help wrapping/layout paths.
- **Risks:** Sensitive to formatting regressions and potential overflow/wrapping bugs.
- **Study notes:** Focused on output stability under dense documentation.

## FILE: `sources/base-system/glibc/argp/tst-argp2.c`
- **Purpose:** Tests hierarchical child grouping and long-help ordering across nested argp trees.
- **Important symbols/config:** `argp1` -> children `argp2/argp3` -> grandchildren `argp4/argp5` with headers/groups; calls `argp_help(... ARGP_HELP_LONG ...)`.
- **Dependencies/integration:** Directly exercises HOL cluster/group ordering logic in `argp-help.c`.
- **Risks:** Catches sort/cluster ordering regressions.
- **Study notes:** Useful fixture for validating `hol_cluster_cmp` behavior.

## FILE: `sources/base-system/glibc/argp/tst-ldbl-argp.c`
- **Purpose:** Verifies long-double formatting path in `argp_error`/`argp_failure`.
- **Important symbols/config:** Options `--error`/`--failure`, format string `"%Lf%f%Lf%f"`, subprocess capture and expected stderr assertions.
- **Dependencies/integration:** Uses support test framework (`capture_subprocess`, `check`), exercises variadic formatting internals from `argp-help.c`.
- **Risks:** ABI/format routing issues around long double conversions across build variants.
- **Study notes:** Important for float ABI compatibility and varargs correctness regression detection.

