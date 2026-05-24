# Research: sources/base-system/coreutils/tests/comm/dash-dash.sh

Source group: `group-001178-9eb0e903f62a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/comm/comm.pl`

- **Purpose**
  - Table-driven regression/behavior test suite for `comm`, covering normal output layout, option combinations, delimiter handling, NUL-terminated mode, totals, argument errors, and sortedness diagnostics.
- **Important symbols/configuration**
  - `$prog = 'comm'`: expected binary under test.
  - `@ENV{LANGUAGE, LANG, LC_ALL} = ('C') x 3`: forces stable English diagnostics for exact `ERR` matching.
  - `@inputs` / `@zinputs`: reusable fixtures for newline-delimited vs NUL-delimited (`-z`) cases.
  - `@Tests`: canonical manifest of cases; each case encodes args, synthetic input files (`IN`), expected `OUT`/`ERR`/`EXIT`.
  - `--check-order` / `--nocheck-order` cases validate disorder detection policy differences.
  - `--output-delimiter` cases validate default tab behavior, custom delimiters, empty delimiter (`NUL`), and duplicate-spec handling.
  - `--total` cases validate summary row formatting in normal and `-z` modes, including with `-123`.
  - `run_tests(...)` and `exit $fail`: hands execution to shared Perl harness and returns aggregate failure code.
- **Dependencies**
  - Perl runtime (`require 5.003`, `use strict`).
  - Coreutils test harness function `run_tests` (provided externally by test framework, not in this file).
  - Environment variables `DEBUG`/`VERBOSE` influence temp retention and verbosity.
- **Integration role**
  - Acts as the high-coverage functional contract for `src/comm` behavior and diagnostics; especially valuable for CLI parsing, sorted-input error semantics, and output formatting stability.
- **Risks / fragile points**
  - Exact string matching for diagnostics is locale- and wording-sensitive; mitigated by `LC_ALL=C` but still brittle to intentional message text changes.
  - Option-parsing expectations (e.g., clustered `-12z`, repeated `--output-delimiter`) can fail when parser behavior changes.
  - Heavy reliance on specific ordering/error timing in out-of-order tests may break with internal algorithm refactors even if user-visible behavior remains acceptable.
- **Study notes**
  - Read as a specification-by-examples matrix: each test name maps directly to one semantic contract.
  - Disorder tests (`ooo*`) are the most nuanced: they distinguish “warn and continue”, “fatal immediately”, and “ignored” modes.
  - Delimiter + `-z` interactions are a key edge area (`zdelim-empty`, `totalz-123`).

## `sources/base-system/coreutils/tests/comm/dash-dash.sh`

- **Purpose**
  - Focused regression test for `comm - -` (both operands from stdin), specifically guarding a historical double-close-on-stdin bug that caused wrong exit status.
- **Important symbols/configuration**
  - `. "${srcdir=.}/tests/init.sh"`: loads shell test framework.
  - `path_prepend_ ./src`, `print_ver_ comm`: ensure testing built binary and log version.
  - `exp` fixture encodes expected three-column `comm` output from paired stdin streams.
  - Pipeline: `seq 9 | sed 'n;n;p' | timeout 10 comm - - >out 2>err`
    - Generates `3,6,9` for stdin, feeds both logical inputs as `- -`.
    - `timeout 10` guards hangs/regressions.
  - `compare exp out` and `compare /dev/null err`: assert output and no stderr noise.
  - `Exit $fail`: framework-style result propagation.
- **Dependencies**
  - POSIX shell + coreutils test helpers from `tests/init.sh`.
  - External commands: `seq`, `sed`, `timeout`, `comm`, `compare`.
- **Integration role**
  - Narrow, high-value regression in the `comm` test set, complementing `comm.pl` by covering stdin aliasing behavior not explicitly exercised there.
- **Risks / fragile points**
  - Relies on `timeout` availability and stable semantics in test environment.
  - Implicit dependence on how `comm` handles two `-` operands from one pipe; small I/O handling changes can alter behavior.
- **Study notes**
  - Good example of a bug-driven test: short, scenario-specific, and anchored to a documented historical failure (“coreutils 9.11 and earlier”).

