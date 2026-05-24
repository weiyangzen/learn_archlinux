# Research: sources/base-system/coreutils/tests/tac/tac-2-nonseekable.sh

Source group: `group-001226-8da3017cb3eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/tac/tac-2-nonseekable.sh`

- **Purpose**: Verifies `tac` behavior on non-seekable/quasi-seekable inputs and stdin-closure edge cases.
- **Important symbols/config**:
  - `path_prepend_ ./src`, `print_ver_ tac` to test built binary.
  - `tac - -` checks repeated stdin operand handling.
  - `/proc/version`, `/sys/kernel/profiling` loop validates special FS files.
  - `returns_ 124 timeout 10 ... && skip_` treats timeout as platform-specific skip condition.
  - `returns_ 1 timeout 10 tac - - <&-` asserts expected failure code when stdin is closed.
- **Dependencies**:
  - Test harness from `tests/init.sh`: `fail`, `framework_failure_`, `compare`, `returns_`, `skip_`, `Exit`.
  - External tools: `timeout`, `cp`, shell redirection semantics.
  - Runtime environment: readable `/proc`/`/sys` entries (Linux-oriented).
- **Integration role**: Regression coverage for IO-path robustness in `tac` (pipes, special files, stdin close behavior, historical heap corruption window).
- **Risks**:
  - Platform variance (`<&-`, timeout semantics) can cause skips or fragile results.
  - `/sys/kernel/profiling` may not exist/readable on many systems, reducing coverage.
- **Study notes**:
  - This test mixes correctness and historical bug sentinels; classify failures by branch (skip-path vs hard fail).
  - Pay attention to dual use of `-` operands (`tac - -`) as a recurring edge condition.

---

### `sources/base-system/coreutils/tests/tac/tac-continue.sh`

- **Purpose**: Ensures `tac` continues processing later operands after an error on an earlier input path (historical pre-5.2.1 regression).
- **Important symbols/config**:
  - `require_root_` + `mount -t tmpfs --options size=1M` creates constrained temp storage.
  - `TMPDIR=$cwd/full_tmp timeout 10 tac - five` forces temp-file pressure while still expecting output for `five`.
  - Checks both timeout/`ENOSPC` diagnostics and output equality (`seq 5 -1 1`).
  - `cleanup_` unmount hook.
- **Dependencies**:
  - Harness helpers: `require_root_`, `getlimits_`, `skip_`, `compare`, `Exit`.
  - System tools/privileges: `mount`, `umount`, `tmpfs`, root permissions.
- **Integration role**: Validates error-recovery and multi-argument continuation behavior under resource exhaustion.
- **Risks**:
  - Root requirement limits CI portability.
  - Environment-specific `ENOSPC` messaging/timeout behavior can be brittle.
  - Cleanup failure could leak mountpoints if interrupted.
- **Study notes**:
  - Core assertion is “error diagnosed + subsequent file still processed,” not merely exit code.
  - This test intentionally exercises temporary-buffer strategy via `TMPDIR`.

---

### `sources/base-system/coreutils/tests/tac/tac-locale.sh`

- **Purpose**: Validates `tac --separator=SEP` with non-ASCII separators in single-byte and UTF-8 locales.
- **Important symbols/config**:
  - `check_separator()` builds input/expected via `env printf`, runs `tac --separator="$(env printf -- "$1")"`.
  - Locale gates:
    - `LC_ALL=en_US.iso8859-1` with charmap normalization (`sed 's/iso/ISO-/'`).
    - `LC_ALL=$LOCALE_FR_UTF8` with UTF-8 check.
  - Cases include single/multi-code-unit separators and `bad_unicode()` probe.
- **Dependencies**:
  - Harness from `tests/init.sh` (`compare`, `framework_failure_`, `bad_unicode`, locale vars).
  - System locale availability and `locale` command behavior.
- **Integration role**: Internationalization regression coverage for separator parsing/matching in `tac`.
- **Risks**:
  - Locale names/charmap output differ across OSes (notably macOS note already handled partially).
  - Missing locales silently reduce tested paths.
- **Study notes**:
  - Test appends newline to output before compare, so expected formatting is deliberate.
  - `env printf` avoids shell builtin differences and supports byte-exact separator construction.

---

### `sources/base-system/coreutils/tests/tac/tac.pl`

- **Purpose**: Main Perl-driven functional/regression suite for `tac`, covering baseline behavior, options, regex separators, NUL mode, pipeline tempdir fallback, and historical memory bugs.
- **Important symbols/config**:
  - `@ENV{LANGUAGE,LANG,LC_ALL}='C'` stabilizes diagnostics/output.
  - `$long_line` (`>16KiB`) targets past double-free regression (`coreutils-8.5`).
  - `@Tests` table encodes named scenarios:
    - basic line reversal variants
    - `-s ""` NUL-separated behavior
    - `-b`, `-s`, `-r` combinations and regex edge cases
    - `TMPDIR` invalid path with pipe input
  - `@Tests = triple_test \@Tests;` expands runs across execution modes (harness-defined).
  - `run_tests(...)` executes and returns aggregate failure.
- **Dependencies**:
  - Perl test framework functions (`triple_test`, `run_tests`) from coreutils test infra.
  - `tac` executable under test.
- **Integration role**: Canonical high-coverage test matrix; complements shell tests by broad option/state combinatorics and known regressions.
- **Risks**:
  - Regex-separator semantics are subtle; false positives possible if expectations misunderstood.
  - Harness abstraction (`triple_test`) can hide mode-specific failures unless logs are inspected.
- **Study notes**:
  - Scenario names often map directly to historical bugs; preserve them when refactoring.
  - The suite is data-driven; easiest extension path is adding `@Tests` entries with focused fixtures.

