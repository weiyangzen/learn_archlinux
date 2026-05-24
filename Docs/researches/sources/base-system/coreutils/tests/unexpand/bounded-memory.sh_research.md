# Research: sources/base-system/coreutils/tests/unexpand/bounded-memory.sh

Source group: `group-001235-072a0ad33ebd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/unexpand/bounded-memory.sh`

- **Purpose**: Regression/perf-safety test to ensure `unexpand` processes unbounded input (`/dev/zero`) without unbounded memory growth.
- **Important symbols/config**:
  - `get_min_ulimit_v_ timeout 10 unexpand /dev/null`: probes minimal virtual-memory requirement.
  - `ulimit -v $(($vm+6000))`: enforces a tight memory cap with small headroom.
  - `timeout 0.5 unexpand </dev/zero`: drives continuous input; expected to be stopped by timeout.
  - Expected exit code `124` (from `timeout`); anything else is treated as memory failure.
- **Dependencies**:
  - `tests/init.sh` helpers: `path_prepend_`, `print_ver_`, `get_min_ulimit_v_`, `skip_`, `Exit`.
  - External tools: `timeout`, shell `ulimit`.
- **Integration role**: Acts as a guardrail in `unexpand` test suite for memory-bounded behavior, complementing functional correctness tests.
- **Risks/fragility**:
  - Timing-sensitive (`timeout 0.5`) on slow/loaded CI.
  - Memory probe/headroom (`+6000`) may be environment-sensitive.
  - Assumes GNU `timeout` semantics for code `124`.
- **Study notes**:
  - This test is about *resource behavior*, not output correctness.
  - Good companion when auditing historical OOM/heap-growth regressions.

---

### `sources/base-system/coreutils/tests/unexpand/mb.sh`

- **Purpose**: Multibyte/Unicode-focused functional and regression tests for `unexpand -a`, including display width, BOM handling, mixed byte streams, and overflow resilience.
- **Important symbols/config**:
  - Locale gate: `LOCALE_FR_UTF8` required; `LC_ALL` set to UTF-8 locale.
  - `-a` exercised heavily (convert all eligible blanks, not first-only).
  - Uses crafted `in`/`exp` fixtures for:
    - UTF-8 letters (`äöüß`), composed vs decomposed accents (`\u00E9` vs `e\u0301`),
    - wide glyphs (`\u3000`, `\uFF0D`),
    - non-Unicode byte `\xFF` interspersed with UTF-8,
    - BOM (`\xEF\xBB\xBF`) with single and multiple files.
  - Overflow regression check:
    - `for mb_mul in 4 6; unexpand -t $(expr $SIZE_MAX / $mb_mul + 1)`
    - Accepts exit `0` or `1`, rejects crash/abnormal termination.
- **Dependencies**:
  - `tests/init.sh` helpers (`getlimits_`, `compare`, `framework_failure_`, `skip_`, `Exit`).
  - `printf` with escape processing via `env printf`.
- **Integration role**: Primary coverage for i18n/mbwidth behavior and known overflow regressions (comments reference v9.11 issue path).
- **Risks/fragility**:
  - Locale availability differences can skip significant coverage.
  - Width behavior depends on libc/wcwidth implementation details.
  - Byte-level mixed encoding cases can expose platform-specific handling.
- **Study notes**:
  - Distinguishes **byte encoding** from **display column width**, which is central to tab-stop conversion.
  - Regression comments provide historical bug anchors (buffer overflow conditions).

---

### `sources/base-system/coreutils/tests/unexpand/unexpand.pl`

- **Purpose**: Main table-driven behavioral test suite for `unexpand`, covering default mode, `-a`, `-t`, legacy syntaxes, edge parsing, POSIX-ish behavior, and historical bug regressions.
- **Important symbols/config**:
  - `@ENV{LANGUAGE, LANG, LC_ALL} = ('C') x 3`: forces stable diagnostic/output locale.
  - `my $limits = getlimits();` and `"$limits->{UINTMAX_OFLOW}"`: drives numeric-overflow option test.
  - `@Tests`: declarative cases with `IN/OUT`, optional `ERR/EXIT`.
  - `run_tests(...)`: shared harness executor.
  - Coverage highlights:
    - baseline spacing/tab conversion (`a*`, `aa-*`, `blanks-*`),
    - infloop regressions (`infloop-*`),
    - `-t` implies `-a`, `--first-only`,
    - extended tab syntax regressions (`3,+6`, `3,/9`),
    - backspace-sensitive logic (`bs*`),
    - undocumented numeric option shorthand (`-7`, `-90`, combos),
    - tab-stop ambiguity comparisons (`ts1`, `ts2`).
- **Dependencies**:
  - Perl test framework functions `getlimits`, `run_tests` (provided externally by coreutils test harness environment).
  - `unexpand` binary under test.
- **Integration role**: Canonical regression matrix for `unexpand`; broadest single source of expected semantics across modes and historical compatibility.
- **Risks/fragility**:
  - Some tests intentionally encode legacy/undocumented behavior, which can constrain refactors.
  - Backspace/tab interaction tests are visually hard to debug.
  - Diagnostic string checks depend on C locale and exact message text.
- **Study notes**:
  - Best entry point for understanding intended semantics and backward-compat constraints.
  - Case names are meaningful bug-history markers; useful when bisecting regressions.

