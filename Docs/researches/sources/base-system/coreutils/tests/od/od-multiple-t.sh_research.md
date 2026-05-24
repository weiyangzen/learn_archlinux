# Research: sources/base-system/coreutils/tests/od/od-multiple-t.sh

Source group: `group-001208-fe24b606411e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/od/big-w.sh`
- Purpose: Regression test for `od -wN` with very large line widths near integer-boundary values (`sqrt(2^31)`, `sqrt(2^63)`), checking both correctness and output-size arithmetic.
- Important symbols/config:
  - Harness: `. tests/init.sh`, `path_prepend_ ./src`, `print_ver_ od`, `very_expensive_`.
  - Locale pin: `LC_ALL=C` for stable formatting.
  - Widths tested: `46340 46341 3037000500 3037000501`.
  - Expected size formula: `expbytes=$((4*$w + 21))`.
- Dependencies: `od`, `printf`, `tr`, `wc`, test harness helpers (`compare`, `framework_failure_`, `Exit`).
- Integration role: Stresses `od` formatting/pathological width handling, especially overflow-sensitive internal calculations and padding logic.
- Risks:
  - Arithmetic assumptions in expected byte formula are format-specific (`-tcz` + one input byte) and brittle if output formatting changes.
  - Marked `very_expensive_`; may impact CI runtime.
- Study notes: Good companion to invalid-width tests; this file checks “huge but valid” behavior, not argument rejection.

## `sources/base-system/coreutils/tests/od/od-N.sh`
- Purpose: Verifies `od -N N` reads no more than `N` bytes and handles `-S` string-width behavior safely.
- Important symbols/config:
  - Sequential read check: `(od -An -N3 -c; od -An -N3 -c) < in`.
  - Multiple regression cases for coreutils `<= 9.7` (`-N` with `-S1/-S10`, invalid address/no output/overflow behaviors).
  - Read-error behavior check: ensure no address output on failure.
- Dependencies: `od`, `printf`, `cat`, harness helpers (`compare`, `returns_`, `framework_failure_`).
- Integration role: Protects read-limit semantics and output correctness under edge formatting paths (`-S` + truncation).
- Risks:
  - Expected formatting includes exact spacing; sensitive to output presentation changes.
  - Conditional branch using `cat .` depends on platform/filesystem semantics.
- Study notes: This is a high-value regression file because it encodes several historically distinct bug classes in one script.

## `sources/base-system/coreutils/tests/od/od-endian.sh`
- Purpose: Validates `od --endian` correctness by comparing endian-swapped input under opposite endian mode.
- Important symbols/config:
  - Local `rev()` shim (avoids dependency on system `rev`).
  - `in='0123456789abcdef'`; chunk-swapping via `in_swapped`.
  - Cross-product test over endian (`little|big`), sizes (`1 2 4 8 16`), and types (`x`, `f`).
- Dependencies: `od`, `sed`, `tac`, `paste`, `tr`, shell functions, harness `compare`.
- Integration role: Functional equivalence test for endian conversion logic across integer/float format units.
- Risks:
  - Relies on availability/behavior of `tac` and text pipeline correctness.
  - Skips unsupported format combos implicitly (`|| continue`), so coverage varies by platform.
- Study notes: Clever oracle design: instead of hardcoded numeric outputs, validates endian transformation invariance.

## `sources/base-system/coreutils/tests/od/od-float.sh`
- Purpose: Regression coverage for floating-point decoding/formatting (`fF`, `fD`, `fL`, `fH`, `fB`) and spacing/stability bugs.
- Important symbols/config:
  - `LC_ALL=C`.
  - Historical bug checks: loss of information, missing column spacing, glibc crash path, NaN handling notes.
  - Feature gates via `$CONFIG_HEADER` for `FLOAT16_SUPPORTED` and `BF16_SUPPORTED`.
  - Confirms `-t f` defaults to double (`fD`) not float (`fF`).
- Dependencies: `od`, `printf`, `tr`, `grep`, harness helpers (`returns_`, `compare`).
- Integration role: Critical ABI/format correctness tests across host-dependent float capabilities and endian behavior.
- Risks:
  - Some assertions are architecture-sensitive; script explicitly documents partial portability assumptions.
  - String-exact float output checks can be libc/printf-format sensitive.
- Study notes: Strong example of balancing strict regression checks with portability fallbacks and feature probing.

## `sources/base-system/coreutils/tests/od/od-j.sh`
- Purpose: Verifies `od -j N` skip semantics on empty and real files, including pseudo-filesystems.
- Important symbols/config:
  - Baseline: `od -j1 /dev/null`.
  - Test set includes normal file copy and possible `/proc`/`/sys` files if readable.
  - Compares behavior between copied regular file and original file for `-j 4096`, including status and stderr.
- Dependencies: `od`, `cp`, `wc`, harness `compare`.
- Integration role: Ensures skip logic consistency across file types where `st_size`/seek behavior may differ.
- Risks:
  - Coverage is environment-dependent (`test -r` gates).
  - `/proc` and `/sys` semantics vary by kernel/config.
- Study notes: Complements Perl `od.pl` `j-proc` case; both target skip correctness on non-regular file behaviors.

## `sources/base-system/coreutils/tests/od/od-multiple-t.sh`
- Purpose: Ensures multiple `-t` format specifiers align consistently in output layout.
- Important symbols/config:
  - Input length fixed to 48 bytes (LCM rationale for size classes).
  - Format list spans char/decimal/octal/unsigned/hex/float widths.
  - Compares actual byte count vs `linewidth * linecount` invariant for each format pair.
- Dependencies: `od`, `seq`, `wc`, `head`, `expr`, harness `compare`.
- Integration role: Layout/column alignment regression test for combined-format rendering paths.
- Risks:
  - Layout invariant can fail on formatting changes that are harmless semantically.
  - Uses shell arithmetic via external tools (`expr`, `wc`) with whitespace-sensitive parsing.
- Study notes: Tests structural consistency rather than numeric correctness; good for formatter refactors.

## `sources/base-system/coreutils/tests/od/od-x8.sh`
- Purpose: Validates `od -t x8` handling of 8-byte quantities and content preservation.
- Important symbols/config:
  - Capability probe: skip if `od -t x8 /dev/null` unsupported.
  - Compares byte multiset from `-t x8` vs `-t x1` after normalization/sort.
- Dependencies: `od`, `tr`, `sed`, `sort`, harness `compare`, `skip_`.
- Integration role: Guards long-quantity hex output path against ordering/formatting regressions.
- Risks:
  - Multiset comparison ignores grouping/order; catches value preservation but not display ordering semantics.
- Study notes: Practical normalization strategy for cross-format equivalence without hardcoding endian-specific literals.

## `sources/base-system/coreutils/tests/od/od.pl`
- Purpose: Table-driven Perl integration test suite for `od`, covering offset parsing, skip behavior, width handling, and error diagnostics.
- Important symbols/config:
  - Uses `getlimits()` and `run_tests()` framework hooks.
  - Forces C locale via `LANGUAGE/LANG/LC_ALL`.
  - Computes `/proc/version` byte count by reading content (avoids unreliable `st_size`).
  - `@Tests` includes:
    - `-j` historical bugs (`j-bug*`, `j-proc`),
    - traditional offset syntax (`+N.`, `+1.b`),
    - invalid/overflow offset diagnostics (ERANGE),
    - very large width behavior (`-w65537`),
    - invalid width rejection (`-w0`, `-w-1`, `-ww`) with exact error text.
- Dependencies: Perl test harness (`getlimits`, `run_tests`), external `od`, environment vars.
- Integration role: High-level acceptance/regression layer complementing shell tests; centralizes many corner cases with expected stdout/stderr/exit codes.
- Risks:
  - Exact stderr string matching is locale/message-text sensitive (mitigated by C locale).
  - Assumes harness-provided functions and limit strings are stable.
- Study notes: This file overlaps several shell tests but adds richer argument/error-path coverage and long-number overflow diagnostics.

