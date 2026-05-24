# Research: sources/base-system/grep/src/searchutils.c

Source group: `group-003293-54a68d9fadaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/grep/src/.gitignore`
- **Purpose:** Ignore generated runtime wrappers/binaries in this directory.
- **Important symbols/configuration:** `/grep`, `/egrep`, `/fgrep`.
- **Dependencies:** Build outputs produced by Automake rules in `Makefile.am`.
- **Integration role:** Keeps source tree clean by excluding local build artifacts from VCS.
- **Risks:** Minimal; stale ignore entries can hide unexpected generated files.
- **Study notes:** Confirms `egrep`/`fgrep` are treated as generated scripts, not hand-maintained binaries here.

## FILE: `sources/base-system/grep/src/Makefile.am`
- **Purpose:** Defines how `grep` and compatibility scripts (`egrep`, `fgrep`) are built/installed.
- **Important symbols/configuration:** `AM_CFLAGS`, `AM_LDFLAGS`, `bin_PROGRAMS=grep`, `bin_SCRIPTS=egrep fgrep`, conditional `USE_PCRE`, duplicate `LDADD` ordering around `$(LIBINTL)`.
- **Dependencies:** `../lib/libgreputils.a`, intl/thread/locale libs, optional `$(PCRE_LIBS)`, source units (`grep.c`, `dfasearch.c`, `kwsearch.c`, `searchutils.c`, optional `pcresearch.c`).
- **Integration role:** Build-system hub for matcher backends and wrapper script generation from `egrep.sh`.
- **Risks:** Link-order sensitivity (noted in comments) can break getopt/intl symbol resolution; conditional PCRE build path must match configure flags.
- **Study notes:** The `egrep fgrep` rule is portability-aware for shells lacking `${0##*/}` semantics.

## FILE: `sources/base-system/grep/src/dfasearch.c`
- **Purpose:** Implements `-G`/`-E`/`awk`-style search path using DFA fast filtering plus regex fallback for complex cases.
- **Important symbols/configuration:** `struct dfa_comp`, `GEAcompile`, `EGexecute`, `kwsmusts`, `possible_backrefs_in_pattern`, `regex_compile`, `dc->kwset_exact_matches`, `dc->patterns`.
- **Dependencies:** `dfa.*` API, GNU regex (`re_compile_pattern`, `re_search`), kwset APIs, globals from `grep.c` (`match_icase`, `match_words`, `match_lines`, `eolbyte`, `localeinfo`, `pattern_file_name`).
- **Integration role:** Primary matcher backend selected by `grep.c` for BRE/ERE and related syntaxes; balances speed (DFA/kwset) and correctness (regex/backrefs).
- **Risks:** Complex multibyte/backref logic; sentinel and bounds assumptions are performance-critical; subtle false positives in backref detection are intentional but can impact compile path.
- **Study notes:** Key optimization pattern is staged matching: kwset prefilter -> DFA/superset -> regex only when needed.

## FILE: `sources/base-system/grep/src/die.h`
- **Purpose:** Central fatal-error macro with compile-time nonzero status verification.
- **Important symbols/configuration:** `die(status, ...)` wraps `error(status, ...)` via `verify_expr` and `assume(false)`.
- **Dependencies:** gnulib `error.h`, `verify.h`.
- **Integration role:** Uniform fatal exit path used across matcher and driver code.
- **Risks:** Macro semantics depend on compiler support for `assume`; misuse with non-constant/zero status intentionally rejected.
- **Study notes:** Encourages optimization and cleaner diagnostics by enforcing known-fatal control flow.

## FILE: `sources/base-system/grep/src/egrep.sh`
- **Purpose:** Runtime compatibility shim for obsolete `egrep`/`fgrep` commands.
- **Important symbols/configuration:** `cmd=${0##*/}`, warning message, `exec @grep@ @option@ "$@"`.
- **Dependencies:** Substitutions from build (`@SHELL@`, `@grep@`, `@option@`) performed by Makefile rule.
- **Integration role:** Preserves legacy command names while delegating to modern `grep` with `-E` or `-F`.
- **Risks:** Warning text is always emitted; behavior depends on generated substitutions and shell compatibility handling in build step.
- **Study notes:** Script is intentionally tiny; most portability logic is in generation step, not here.

## FILE: `sources/base-system/grep/src/grep.c`
- **Purpose:** Main program driver: option parsing, pattern collection/dedup, matcher selection/compilation, file traversal, buffered scanning, output formatting, and exit semantics.
- **Important symbols/configuration:** `main`, option tables (`short_options`, `long_options`), pattern tracking (`pattern_array`, `patloc`, `update_patterns`), matcher table (`matchers[]`, `setmatcher`), IO engine (`reset`, `fillbuf`, `grepbuf`, `grep`), traversal (`grepfile`, `grepdesc`, `grepdirent`), color parsing (`parse_grep_colors`), globals exported to matchers (`match_icase`, `match_words`, `match_lines`, `eolbyte`, `localeinfo`).
- **Dependencies:** gnulib utilities (`fts_`, `exclude`, `hash`, `safe-read`, `xalloc`, `colorize`, etc.), matcher modules (`GEA/F/P compile+execute`), POSIX file APIs (`openat`, `lseek`, `fstat`), locale/NLS.
- **Integration role:** Orchestrator that binds command-line behavior to backend match engines and controls all input/output policy.
- **Risks:** High complexity and many feature interactions (`-z`, multibyte, binary detection, recursion, context, color, `-o`, `-m`, `-q`); buffering/sentinel logic and seek/drain behavior are correctness-sensitive.
- **Study notes:** Read in passes: (1) option state machine, (2) pattern pipeline, (3) matcher routing optimizations (`try_fgrep_pattern`, `fgrep_to_grep_pattern`), (4) buffered scan/output path.

## FILE: `sources/base-system/grep/src/grep.h`
- **Purpose:** Minimal shared interface exposing grep driver state/functions to matcher modules.
- **Important symbols/configuration:** externs `match_icase`, `match_words`, `match_lines`, `eolbyte`, `pattern_file_name`.
- **Dependencies:** `idx.h` and consumers in search backends.
- **Integration role:** Keeps matcher modules decoupled from full `grep.c` internals while sharing required runtime flags.
- **Risks:** Global mutable state coupling; backend behavior depends on these extern flags being initialized before compile/execute.
- **Study notes:** Small header but critical contract boundary for all matcher implementations.

## FILE: `sources/base-system/grep/src/kwsearch.c`
- **Purpose:** Implements fixed-string matcher backend (`-F`) using kwset, with regex fallback for tricky `-w` cases.
- **Important symbols/configuration:** `struct kwsearch`, `Fcompile`, `Fexecute`, `kwsearch->re` lazy compile via `GEAcompile` for word-boundary edge cases.
- **Dependencies:** kwset API, shared locale/word helpers (`mb_goback`, `wordchar_*`), and optional DFA/regex path via `fgrep_to_grep_pattern` + `GEAcompile`/`EGexecute`.
- **Integration role:** Fast path for multi-pattern literal matching; selected by `grep.c` directly or via conversion from regex modes.
- **Risks:** Multibyte boundary handling is subtle; fallback conditions for `-w` and non-multibyte locales can be hard to reason about.
- **Study notes:** Performance strategy is literal kwset first, then only escalate to regex when literal+boundary logic is insufficient.

## FILE: `sources/base-system/grep/src/pcresearch.c`
- **Purpose:** Implements Perl-compatible regex backend (`-P`) using PCRE2, including JIT and UTF/error handling.
- **Important symbols/configuration:** `struct pcre_comp`, `Pcompile`, `Pexecute`, `jit_exec`, compatibility macros for older PCRE2, `MATCH_INVALID_UTF`.
- **Dependencies:** PCRE2 library, locale globals, grep fatal/error helpers (`die`, `input_filename`), and `match_icase/match_words/match_lines`.
- **Integration role:** Optional backend compiled under `USE_PCRE`/`HAVE_LIBPCRE`, selected by `-P`.
- **Risks:** Feature/behavior differs by PCRE2 version and compile-time macros; currently restricts `-P` to single pattern and certain locale modes.
- **Study notes:** Important to track error mapping and JIT stack/depth growth loops for operational robustness.

## FILE: `sources/base-system/grep/src/search.h`
- **Purpose:** Shared matcher-layer header: declarations, shared inline multibyte helpers, and cross-module globals.
- **Important symbols/configuration:** matcher APIs (`GEA/F/P compile+execute`), word helpers, `localeinfo` extern, inlines `imbrlen` and `mb_clen`.
- **Dependencies:** `system.h`, `grep.h`, `dfa.h`, `kwset.h`, `localeinfo.h`, `<regex.h>`.
- **Integration role:** Core interface unifying all search backends and utilities.
- **Risks:** Inline multibyte conversion assumptions propagate broadly; header-level contract drift would impact all matcher files.
- **Study notes:** Start here to map backend call signatures and shared helper responsibilities.

## FILE: `sources/base-system/grep/src/searchutils.c`
- **Purpose:** Implements matcher support utilities for word-boundary logic, kwset initialization, and multibyte backtracking.
- **Important symbols/configuration:** `wordinit`, `kwsinit`, `mb_goback`, `wordchars_size`, `wordchar_next`, `wordchar_prev`, `sbwordchar[]`.
- **Dependencies:** locale tables (`localeinfo.sbctowc`, `sbclen`), Unicode classification (`c32isalnum`), kwset allocation.
- **Integration role:** Shared utility layer used by `dfasearch.c` and `kwsearch.c` for consistent `-w` and multibyte semantics.
- **Risks:** `mb_goback` has encoding-specific control flow and sentinel assumptions; mistakes can cause boundary mis-detection in non-UTF multibyte locales.
- **Study notes:** `mb_goback` is the key function to understand for cross-byte boundary safety.

## FILE: `sources/base-system/grep/src/system.h`
- **Purpose:** Project portability/common utility header for source files in this directory.
- **Important symbols/configuration:** constants `EXIT_TROUBLE`, `NCHAR`; macros `STREQ`, `FALLTHROUGH`, `IGNORE_DUPLICATE_BRANCH_WARNING`; `to_uchar`; ASAN feature gating and poison/unpoison declarations.
- **Dependencies:** gnulib headers (`configmake`, `same-inode`, etc.), libc headers, gettext/locale.
- **Integration role:** Baseline portability shim used by `grep.c` and matcher sources.
- **Risks:** Macro behavior can vary by compiler/version; sanitizer stubs vs real hooks depend on build flags.
- **Study notes:** Essential for understanding many nonstandard-looking macros and diagnostic control idioms in the codebase.

