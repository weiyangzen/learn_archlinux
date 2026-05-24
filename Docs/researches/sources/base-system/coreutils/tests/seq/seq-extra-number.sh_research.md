# Research: sources/base-system/coreutils/tests/seq/seq-extra-number.sh

Source group: `group-001219-2c880cbd423f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/seq/seq-epipe.sh`
- **Purpose:** Verifies `seq` exits with an error when stdout pipe breaks (`EPIPE`) while `SIGPIPE` is ignored.
- **Important symbols/config:** `trap_sigpipe_or_skip_`, `require_bash_as_SHELL_`, `timeout 10`, pipeline `seq inf | head -n1`, expected exit code `1`, stderr prefix check `^seq: write error: `.
- **Dependencies:** Coreutils test harness (`tests/init.sh` helpers), `bash`, `timeout`, `head`, `grep`.
- **Integration role:** Regression test for signal/error-handling path in `seq` write loop; ensures explicit write-error reporting instead of silent success or wrong status.
- **Risks:** Platform shell variance (explicit OpenIndiana note), locale/error-text sensitivity in grep, timeout-based behavior can mask hangs as infra noise.
- **Study notes:** It validates both observable output (`out` should be first line `1`) and process status (`code` file), so it checks pipeline correctness plus internal exit semantics.

## `sources/base-system/coreutils/tests/seq/seq-extra-number.sh`
- **Purpose:** Tests `seq.c:print_numbers()` “print_extra_number” logic for endpoint emission correctness.
- **Important symbols/config:** Two golden outputs (`exp1`, `exp2`), `seq 0 0.000001 0.000003`, `seq -f "%g=" 1000000 1000000`.
- **Dependencies:** Harness compare helpers; `seq` formatting option `-f`.
- **Integration role:** Covers floating endpoint inclusion and prior duplicate-line bug (pre-8.32) when start=end under custom formatting.
- **Risks:** Precision-sensitive expectations can vary if numeric formatting logic changes; `%g` behavior is central.
- **Study notes:** Test 2 is especially useful for preventing accidental “extra final print” in one-element ranges.

## `sources/base-system/coreutils/tests/seq/seq-io-errors.sh`
- **Purpose:** Ensures `seq` detects output I/O failures (writing to `/dev/full`) across fast and slow generation paths.
- **Important symbols/config:** Guard `test -w /dev/full && test -c /dev/full`, helper `timed_seq_fail() { timeout 10 seq ... >/dev/full; }`, expected return `1`.
- **Dependencies:** `/dev/full` device node, `timeout`, harness `returns_`.
- **Integration role:** Protects against infinite-loop regressions and missing write-error propagation in both `seq_fast` and `print_numbers`.
- **Risks:** Systems without `/dev/full` skip coverage; timeout introduces nondeterministic failure mode if host is overloaded.
- **Study notes:** Third case intentionally uses a huge finite range to force either immediate I/O failure or timeout, catching slow-path runaway behavior.

## `sources/base-system/coreutils/tests/seq/seq-locale.sh`
- **Purpose:** Checks decimal formatting consistency when locale setup partially fails (`LC_ALL` invalid, `LC_NUMERIC` valid).
- **Important symbols/config:** `LC_ALL= LANG=invalid LC_NUMERIC=$LOCALE_FR_UTF8`, `seq 0.1 0.2 0.7`, `uniq -w2` and line-count check.
- **Dependencies:** Availability of `$LOCALE_FR_UTF8`; `uniq`, `wc`.
- **Integration role:** Regression for mixed decimal separators caused by inconsistent locale initialization (historical 8.30-era issue).
- **Risks:** Locale availability/definition differs by environment; heuristic `uniq -w2` assumes short normalized prefix is sufficient signal.
- **Study notes:** It does not assert exact locale symbol; it asserts internal consistency across the generated series.

## `sources/base-system/coreutils/tests/seq/seq-long-double.sh`
- **Purpose:** Validates behavior at floating/integer precision boundaries, including long-double-sensitive paths and a newer `inf` parsing case.
- **Important symbols/config:** `getlimits_` (`INTMAX_MAX`, `INTMAX_OFLOW`), compile-time gate via `long.c` for glibc and `sizeof(long double) > sizeof(double)`, test case “fixed in v9.8” with `a=18446744073709551617; seq $a inf | head -n1`.
- **Dependencies:** C compiler (`$CC`), glibc feature macros, harness limit variables.
- **Integration role:** Prevents off-by-one/extra-number errors at representational limits and ensures numeric-token handling when mixed with `inf`.
- **Risks:** Skips on non-glibc or equal-size double/long-double targets, so portability matrix coverage is intentionally partial.
- **Study notes:** The first assertion is strict two-line output for `[INTMAX_MAX, INTMAX_OFLOW]`, guarding conversion/rounding edge paths.

## `sources/base-system/coreutils/tests/seq/seq-precision.sh`
- **Purpose:** Broad precision/format stability suite for integer, decimal, hex, exponent, width, and extreme exponent inputs.
- **Important symbols/config:** `getlimits_` (`LONG_MIN`), repeated `compare` against exact expected files, loop generating long digit strings, checks for `inf` start/end behavior, `seq 1e$LONG_MIN` stderr emptiness.
- **Dependencies:** `head`, `uniq`, `wc`, `printf`, shell loop tools (`tr`), harness helpers.
- **Integration role:** Central regression net for formatting path selection (`seq_fast` vs general), auto precision, width logic, and UB-resistant exponent parsing.
- **Risks:** Exact string comparisons are brittle by design; very large numeric-loop cases can expose environment performance quirks.
- **Study notes:** The undefined-behavior guard (`1e$LONG_MIN`) is a sanitizer-informed regression test, not just functional output validation.

## `sources/base-system/coreutils/tests/seq/seq.pl`
- **Purpose:** Main table-driven functional/regression suite for `seq`, covering arguments, formatting, width, locale, long numbers, separators, fast-path selection, and invalid inputs.
- **Important symbols/config:**  
  - `@ENV{LANGUAGE,LANG,LC_ALL}='C'` for stable diagnostics.  
  - `$err_inc_zero`, `$err_nan_arg` canonical error messages.  
  - `$locale` from `LOCALE_FR_UTF8` with fallback to `C`.  
  - Long-number fixtures `$p/$q/$r` (81-digit patterns).  
  - `@Tests` entries using keys `OUT`, `EXIT`, `ERR`, `ENV`, `OUT_SUBST`, `ERR_SUBST`.
- **Dependencies:** Perl test harness function `run_tests(...)` (provided externally), executable `seq`, locale env support.
- **Integration role:** High-coverage compatibility and historical-regression backbone; consolidates many bug-era checks with explicit version comments.
- **Risks:** Hard-coded English diagnostics depend on `C` locale setup; some substitutions mask minor representation differences; large matrix can hide which subsystem failed without targeted reruns.
- **Study notes:** The post-processing loop appends newline to all expected `OUT` payloads uniformly, reducing per-case boilerplate and avoiding false negatives from missing trailing newlines.

