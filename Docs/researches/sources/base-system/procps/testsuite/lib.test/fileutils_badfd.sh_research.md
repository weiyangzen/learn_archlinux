# Research: sources/base-system/procps/testsuite/lib.test/fileutils_badfd.sh

Source group: `group-004397-5062818160d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/procps/testsuite/lib.test/fileutils.exp`
- **Purpose**: Expect-based test driver for `src/tests/test_fileutils`, validating normal output and error handling for write failures.
- **Important symbols/config**:
  - `noarg`, `badfd`, `full`: command paths built from `${topdir}` / `${srcdir}`.
  - `spawn ...` + `expect_pass "$test" "..."`
  - Test cases:
    - no args -> expects `Hello, World!`
    - bad FD -> expects `write error: Bad file descriptor`
    - full device -> expects `write error: No space left on device`
- **Dependencies**:
  - Expect/Tcl test harness (`spawn`, `expect_pass`).
  - External scripts: `fileutils_badfd.sh`, `fileutils_full.sh`.
  - Built helper binary: `src/tests/test_fileutils`.
- **Integration role**: Verifies library-facing file write behavior under both success and POSIX error conditions; acts as regression coverage for error reporting strings.
- **Risks**:
  - Exact string matching is brittle (locale/message wording changes can fail tests).
  - Path concatenation assumes expected `${topdir}`/`${srcdir}` layout.
- **Study notes**: `expect_pass` is harness-provided (not defined here), so broader pass/fail semantics come from common testsuite infrastructure.

### `sources/base-system/procps/testsuite/lib.test/fileutils_badfd.sh`
- **Purpose**: Induce `EBADF` by closing stdout before running `test_fileutils`.
- **Important symbols/config**:
  - `${PWD}/../src/tests/test_fileutils >&-` closes file descriptor 1 in `sh` redirection syntax.
- **Dependencies**:
  - POSIX shell behavior for `>&-`.
  - Relative location of `../src/tests/test_fileutils` from runtime `PWD`.
- **Integration role**: Fault-injection helper used by `fileutils.exp` to validate write-error path.
- **Risks**:
  - Uses `PWD`-relative path; fragile if test runner changes working directory unexpectedly.
- **Study notes**: Minimal script by design; no internal assertions, result is validated by outer Expect test.

### `sources/base-system/procps/testsuite/lib.test/fileutils_full.sh`
- **Purpose**: Induce `ENOSPC` by redirecting stdout to `/dev/full`.
- **Important symbols/config**:
  - `${PWD}/../src/tests/test_fileutils > /dev/full`.
- **Dependencies**:
  - Linux `/dev/full` availability/semantics.
  - Relative location of `../src/tests/test_fileutils`.
- **Integration role**: Fault-injection helper paired with `fileutils.exp` to verify “no space left” error handling.
- **Risks**:
  - Non-Linux or constrained environments may lack `/dev/full`, causing false failures.
  - Same `PWD` path fragility as above.
- **Study notes**: Good targeted negative test; tightly scoped to stderr message behavior under forced write failure.

### `sources/base-system/procps/testsuite/lib.test/strutils.exp`
- **Purpose**: Expect-based test driver for `src/tests/test_strutils`, focusing on argument parsing and conversion helpers.
- **Important symbols/config**:
  - `teststr` points to `${topdir}src/tests/test_strutils`.
  - Cases cover:
    - no args -> `test_strutils: no arguments`
    - valid long (`1`) -> `1`
    - invalid long (`fail`) -> `strtol_or_err: 'fail'`
    - valid double (`1.1`) -> `1.100000`
    - invalid double (`fail`) -> `strtod_or_err: 'fail'`
- **Dependencies**:
  - Expect/Tcl harness (`spawn`, `expect_pass`).
  - Built helper binary `test_strutils`.
- **Integration role**: Regression coverage for string-to-number utility wrappers and their diagnostics.
- **Risks**:
  - Hardcoded textual diagnostics may break on formatting/message refactors.
  - Output formatting expectation (`1.100000`) ties tests to specific `printf` behavior.
- **Study notes**: Test matrix is concise but meaningful: includes both success/failure paths for integer and floating-point conversion.

