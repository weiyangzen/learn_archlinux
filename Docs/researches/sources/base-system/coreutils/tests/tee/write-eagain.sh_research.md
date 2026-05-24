# Research: sources/base-system/coreutils/tests/tee/write-eagain.sh

Source group: `group-001228-d978855c5db7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/tee/append.sh`

**Purpose**
- Verifies `tee` append behavior for both `-a` and `--append`.
- Confirms behavior with many output operands (13 files, matching POSIX minimum support expectation).

**Important symbols / configuration**
- Harness setup: `. tests/init.sh`, `path_prepend_ ./src`, `print_ver_ tee`.
- Loop over append options: `for opt in -a --append`.
- Multi-target setup: `files=$(seq 13)`.
- Duplicate append flags generated via `opts=...` to ensure repeated `-a/--append` does not change semantics.
- Assertions via `compare`, failure tracking via `fail`.

**Dependencies**
- Coreutils test framework helpers: `framework_failure_`, `compare`, `Exit`.
- External tools: `seq`, `cat`, `tee`, shell redirections.

**Integration role**
- Regression coverage for append semantics and CLI option parsing.
- Ensures `tee` writes correctly to stdout and all file outputs across initial write and append phases.

**Risks / edge cases**
- Heavy reliance on shell word-splitting (`tee $files`, generated `$opts`), acceptable here but brittle if filenames had whitespace (not the case in this test).
- Tests correctness of content, not timing/concurrency behavior.

**Study notes**
- Useful pattern for testing identical behavior across short/long options.
- Explicitly encodes POSIX “13 file operands” expectation in a practical way.

---

## `sources/base-system/coreutils/tests/tee/short-write.sh`

**Purpose**
- Tests `tee` handling of short writes (partial `write(2)` results).
- Guards against historical behavior where short write was treated as fatal (comment references coreutils 9.11).

**Important symbols / configuration**
- Requires `strace` via `uses_strace_`.
- Fault injection wrapper:
  - `short_write()`: `strace ... -e inject=write:retval=1:when=1..5`.
- Expected files:
  - `file1-exp` contains `abcdef`.
  - `out-exp` contains `f` (consistent with injected short-write sequence effect).
- Uses `returns_ 0 ...` to avoid stderr noise from tracing affecting status checks.

**Dependencies**
- Coreutils test harness: `uses_strace_`, `returns_`, `compare`, `skip_`.
- Runtime tools: `strace`, `tee`, standard shell IO redirection.

**Integration role**
- Syscall-level robustness test validating retry/progress behavior under partial writes.
- Complements functional tests by simulating kernel-level anomalies.

**Risks / edge cases**
- Linux/strace-specific; portability depends on `strace` inject support.
- Injection timing (`when=1..5`) is tightly coupled to observed syscall sequence.

**Study notes**
- Good example of deterministic fault injection in shell tests.
- Demonstrates how expected output can intentionally differ from full input under controlled short-write scenarios.

---

## `sources/base-system/coreutils/tests/tee/tee.sh`

**Purpose**
- Broad baseline and regression test suite for `tee` behavior:
  - basic copying,
  - EOF handling,
  - unbuffered output,
  - many operands,
  - `-` filename semantics,
  - handling failing outputs (`/dev/full`, unwritable files),
  - early exit on closed pipes,
  - nonblocking outputs,
  - `--output-error` mode semantics.

**Important symbols / configuration**
- Harness setup: `. tests/init.sh`, `path_prepend_ ./src`, `print_ver_ tee`.
- Utility helpers/functions:
  - `tee_output`, `tee_exited`, `read_fifo_delayed`, `read_fifo`, `cleanup_`.
- Platform gating:
  - `/dev/full` checks (`test -w/-c`),
  - `case $host_os in aix*) ...` skip branch,
  - privilege-sensitive unwritable-file test via `uid_is_privileged_`.
- Reliability controls:
  - `timeout 10`, `retry_delay_`, FIFO via `mkfifo_or_skip_`.
- Mode matrix for `--output-error`:
  - default, `-p`, `warn`, `exit`, `exit-nopipe`.

**Dependencies**
- Coreutils test framework: `returns_`, `retry_delay_`, `mkfifo_or_skip_`, `uid_is_privileged_`, `Exit`.
- External commands: `tee`, `yes`, `timeout`, `dd`, `cmp`, `wc`, `seq`, `chmod`, FIFO and device files.

**Integration role**
- Primary integration/regression coverage for `tee` in realistic pipeline and error conditions.
- Connects POSIX requirements, historical bug behavior, and implementation-specific error-policy modes.

**Risks / edge cases**
- Timing-sensitive (`sleep`, background jobs, retry windows) and thus potentially flaky on slow/loaded systems.
- Device/filesystem assumptions (`/dev/full`, FIFOs, permissions) may vary by environment.
- Exit-code behavior around SIGPIPE is platform-specific; script captures this with `pipe_status`.

**Study notes**
- This is the most comprehensive `tee` behavioral spec in the set.
- Good reference for expected semantics of `--output-error` and `-p` under pipe failures.

---

## `sources/base-system/coreutils/tests/tee/write-eagain.sh`

**Purpose**
- Verifies `tee` behavior when a `write` fails with `EAGAIN`.
- Regression guard for prior infinite-loop bug (comment references coreutils 9.11).

**Important symbols / configuration**
- Requires `strace` (`uses_strace_`).
- Fault injection wrapper:
  - `write_eagain()`: `strace ... -e inject=write:error=EAGAIN:when=1`.
- Executes `returns_ 0 write_eagain tee file1 <exp >out 2>err`.
- Validates both outputs (`file1`, `out`) and clean stderr.

**Dependencies**
- Coreutils harness: `uses_strace_`, `returns_`, `compare`, `skip_`.
- External tools: `strace`, `timeout`, `tee`.

**Integration role**
- Focused syscall-fault regression test covering nonblocking/transient error handling path.
- Complements short-write test with explicit `errno`-based failure scenario.

**Risks / edge cases**
- Strace injection support is required; skipped otherwise.
- Like other injected tests, depends on syscall ordering assumptions (`when=1`).

**Study notes**
- Clear minimal reproduction style: single-byte payload, one injected failure, strict output checks.
- Useful template for testing “transient errno should not hang” behavior.

