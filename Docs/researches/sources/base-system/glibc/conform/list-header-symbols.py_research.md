# Research: sources/base-system/glibc/conform/list-header-symbols.py

Source group: `group-002262-d71595c0d1e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/conform/Makefile`
- **Purpose:** Build orchestration for glibc conformance tests in `conform/`, covering header-content conformance and namespace/link-namespace checks across multiple standards.
- **Important symbols/configuration:**
  - `conformtest-standards`: `ISO`, `ISO11`, `ISO99`, `POSIX`, `POSIX2008`, `UNIX98`, `XOPEN2K`, `XOPEN2K8`, `XPG4`, `XPG42`.
  - Per-standard header lists (`conformtest-headers-*`) define test matrix.
  - `tests-special` aggregates generated targets: header-list checks, per-header `conform.out`, symbol lists, and per-header `linknamespace.out`.
  - `ifneq (yes,$(fast-check))`: skips heavy per-header conform tests in fast mode.
  - `conformtest-cc-flags`: includes internal include paths and disables file/time bits source feature toggles for stable conformance behavior.
  - `conformtest-xfail` and `test-xfail-*`: expected-failure plumbing (including conditional `xfail[cond]` support via sysdeps).
  - `conformtest-cross`: disables runtime executions when cross-compiling.
- **Dependencies:** `../Makeconfig`, `../Rules`, data files `data/*.h-data`, scripts `check-header-lists.sh`, `conformtest.py`, `list-header-symbols.py`, `linknamespace.py`, plus toolchain (`CC`, `PYTHON`, `READELF`) and built static libs (`libc.a`, `libm.a`, `librt.a`, `libdl.a`, thread lib).
- **Integration role:** Central dispatcher tying source expectations (`*.h-data`) to generated test outputs and glibc test harness evaluation (`$(evaluate-test)`).
- **Risks:** Header lists can drift from expectation data; xfail entries can mask regressions if stale; static-lib symbol inspection is heuristic-dependent; cross mode reduces coverage (no execution subtests).
- **Study notes:** Track how `sysdeps` fragments set `conformtest-xfail-conds`; compare comments about missing expectations (`stdatomic.h`, `trace.h`, `stropts.h`, `ndbm.h`) with current implementation status.

## `sources/base-system/glibc/conform/check-header-lists.sh`
- **Purpose:** Validates that Makefile’s expected header list for a standard matches headers that actually produce non-empty expectations after preprocessing.
- **Important symbols/configuration:**
  - Inputs: `std`, `CC`, `expected_list`, `all_data_files`.
  - Preprocess logic: `CC -D$std -x c -E` on each `*-data` file; strips preprocessor lines and blanks.
  - Emits “Missing expectations” and “Spurious expectations”; exits non-zero on mismatch.
- **Dependencies:** POSIX shell, `sed`, C compiler preprocessor behavior, expectation files under `data/`.
- **Integration role:** Guardrail ensuring declared per-standard header coverage in Makefile stays synchronized with `data/*-data`.
- **Risks:** Word-splitting/list matching is whitespace-sensitive; behavior depends on preprocessor conditionals and macro definitions; only checks presence/absence, not semantic correctness.
- **Study notes:** Useful first failure triage point when adding/removing `h-data` conditions for standards.

## `sources/base-system/glibc/conform/conformtest.py`
- **Purpose:** Core engine that parses expectation lines and runs compile/execute/namespace subtests for one `(standard, header)` pair.
- **Important symbols/configuration:**
  - Test model classes: `ElementTest`, `ConstantTest`, `SymbolTest`, `TypeTest`, `TagTest`, `FunctionTest`, `VariableTest`, `MacroFunctionTest`, `MacroStrTest`.
  - `HeaderTests` state machine handles:
    - Allowlist accumulation (`allow`, `allow_fnmatch`, `allow-header`).
    - Optional/XFAIL semantics including conditional `xfail[...]`.
    - Group behavior: one failed required subtest skips related subtests; missing optional marks group ignored.
  - Namespace check preprocesses with `-P -Wp,-dD` and scans identifiers against allowed names + standard keyword sets from `glibcconform.KEYWORDS`.
  - Compile flags:
    - `cflags_namespace` uses `_ISOMAC` and per-standard flags.
    - `cflags` additionally neutralizes `__attribute__` to avoid type-signature interference.
  - Optimization: “combined” compile run for non-optional/non-xfail compile subtests.
- **Dependencies:** Python stdlib (`argparse`, `re`, `subprocess`, `tempfile`...), local `glibcconform.py`, compiler/linker/runtime wrappers from Makefile.
- **Integration role:** Produces per-header `conform.out` consumed by test harness; implements most conformance policy logic.
- **Risks:** Heavy reliance on regex/token parsing of data lines and preprocessed output; `shell=True` command construction requires trusted inputs; combined-test optimization can obscure which fragment failed until fallback runs.
- **Study notes:** Read this together with `data/<header>-data` grammar to understand exact expectation syntax and failure modes.

## `sources/base-system/glibc/conform/glibcconform.py`
- **Purpose:** Shared constants/utilities for conform scripts.
- **Important symbols/configuration:**
  - `CFLAGS`: per-standard compiler mode/feature-test macro mapping.
  - `KEYWORDS_*` and `KEYWORDS`: reserved keyword sets used for namespace filtering.
  - `list_exported_functions()`: compiles a header with `-aux-info`, parses function identifiers, returns exported function names.
- **Dependencies:** Python stdlib, compiler support for `-aux-info`.
- **Integration role:** Single source of truth for standard-specific compile modes and keyword policy used by both conformance and link-namespace tools.
- **Risks:** `-aux-info` parsing is intentionally “not fully general”; compiler-specific output changes could break parsing or miss symbols.
- **Study notes:** Any standard addition/change should update both `CFLAGS` and `KEYWORDS` here before higher-level scripts.

## `sources/base-system/glibc/conform/linknamespace.py`
- **Purpose:** Checks whether using symbols from a header pulls in non-reserved external symbols at link namespace level.
- **Important symbols/configuration:**
  - `ALLOWLIST`: temporary exceptions (`stdin`, `stdout`, `stderr`, `re_syntax_options`) tied to known bugs.
  - `list_syms()`: parses `readelf -s` output for `GLOBAL`/`WEAK` symbol info.
  - Main algorithm:
    - Load allowed symbols (`stdsyms + ALLOWLIST`).
    - Build symbol/object dependency maps from standard libraries.
    - Generate undefined refs from header-exported C symbols.
    - Traverse undefined-symbol closure across objects to find brought-in symbols.
    - Report non-underscore symbols not in allowed set.
- **Dependencies:** `glibcconform.list_exported_functions`, `readelf`, compiler, static library symbol dumps from Makefile.
- **Integration role:** Produces per-header `linknamespace.out`; complements compile-time namespace checks with ELF/link-level analysis.
- **Risks:** Script itself documents heuristic limitations and potential false positives/negatives (macro/data-only paths, crt/libgcc-only paths, option sensitivity, static-vs-dynamic mismatch).
- **Study notes:** The embedded limitations/comments are essential for interpreting failures; not every report is a strict standards violation without manual follow-up.

## `sources/base-system/glibc/conform/list-header-symbols.py`
- **Purpose:** Generates per-standard symbol allowlist from header-exported functions plus known extra reserved symbols.
- **Important symbols/configuration:**
  - `EXTRA_SYMS`: manual per-standard additions for data symbols or macro-vs-linkage-unspecified identifiers (e.g., `errno`, `environ`, `in6addr_any`).
  - CLI takes `--headers`, `--standard`, `--cc`, `--flags`; unions symbols from all headers and prints sorted non-underscore names.
- **Dependencies:** `glibcconform.list_exported_functions`; correctness of `EXTRA_SYMS` curation.
- **Integration role:** Feeds `symlist-<STD>` inputs for `linknamespace.py` to decide which symbols are reserved.
- **Risks:** Comment notes lists may be non-exhaustive; omissions create false namespace violations downstream, stale extras can hide real issues.
- **Study notes:** When linknamespace failures appear systematic for one standard, audit `EXTRA_SYMS[STD]` first.

