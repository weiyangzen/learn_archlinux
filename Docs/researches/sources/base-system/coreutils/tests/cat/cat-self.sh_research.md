# Research: sources/base-system/coreutils/tests/cat/cat-self.sh

Source group: `group-001171-8c1ca52d2191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/cat/cat-E.sh`
- **Purpose:** Regression tests for `cat -E` end-of-line rendering, especially around carriage-return/newline edge cases (`\r`, `\n`, `\r\n`) across file boundaries and buffer boundaries.
- **Important symbols/configuration:** `cat -E`; fixtures `in`, `in2`, `in2b`, `exp`, `out`; test harness helpers `framework_failure_`, `compare`, `Exit $fail`.
- **Dependencies:** `tests/init.sh` setup (`path_prepend_ ./src`, `print_ver_ cat`), shell builtins, `printf`, `cat`.
- **Integration role:** Guards correctness of visible-EOL formatting logic in `cat`, including historically broken behavior noted in comments (placement of `$`).
- **Risks:** Buffer-sensitive behavior can regress with I/O/path optimizations; cross-file `\r\n` joining is subtle and easy to break.
- **Study notes:** Good map of CR/LF corner cases; expected outputs encode precise semantics (`^M$` handling and when raw `\r` should remain).

### `sources/base-system/coreutils/tests/cat/cat-buf.sh`
- **Purpose:** Ensures processed output from `cat -v` is emitted promptly (not excessively buffered).
- **Important symbols/configuration:** FIFO `mkfifo_or_skip_ fifo`; background `dd count=1 if=fifo > out`; function `cat_buf_1`; `retry_delay_ cat_buf_1 .1 6`.
- **Dependencies:** `tests/init.sh`; `mkfifo`, `dd`, `sleep`, `cat -v`; cleanup hook `cleanup_()` killing background PID.
- **Integration role:** Timing/streaming behavior check to catch latency regressions in transformed output mode.
- **Risks:** Timing-sensitive/flaky potential; mitigated via FIFO synchronization and retry helper.
- **Study notes:** Uses FIFO (not plain pipe) to increase chance of per-write read separation, making buffering bugs observable.

### `sources/base-system/coreutils/tests/cat/cat-proc.sh`
- **Purpose:** Verifies `cat -E` on `/proc` data is equivalent to plain `cat` modulo inserted `$`.
- **Important symbols/configuration:** target `f=/proc/cpuinfo`; normalization pipeline `sed 's/[0-9][0-9]*/D/g' | tr -d '$'`; `skip_` if file absent.
- **Dependencies:** `tests/init.sh`; `/proc` availability; `sed`, `tr`, `cat`.
- **Integration role:** Protects compatibility with procfs pseudo-files, where content can be dynamic/non-regular.
- **Risks:** `/proc/cpuinfo` can change between reads; numeric redaction reduces but may not eliminate race-induced diffs.
- **Study notes:** Explicitly documents nondeterminism concern; normalization strategy is central to test stability.

### `sources/base-system/coreutils/tests/cat/cat-self.sh`
- **Purpose:** Validates behavior when input and output refer to same file/FD, including POSIX example and newer self-copy cases.
- **Important symbols/configuration:** `returns_ 1` for expected failures; many self-reference scenarios (`>>`, `1<>file`, stdin/stdout redirection); regression note for coreutils `9.5`/`9.6`.
- **Dependencies:** `tests/init.sh`; shell redirection semantics; `cat`, `compare`.
- **Integration role:** Critical safety/termination coverage for self-overwrite and mixed-FD cases, preventing hangs/corruption and enforcing defined diagnostics.
- **Risks:** Highly dependent on descriptor/open-mode semantics; platform/shell differences can expose latent bugs.
- **Study notes:** Distinguishes allowed self-copy flows from rejected ones; includes append-mode FD regression simulation (`exec 3<`, `exec 4>>`).

### `sources/base-system/coreutils/tests/cat/splice.sh`
- **Purpose:** Exercises `cat` paths using `splice`/zero-copy syscalls and validates fallback/error handling.
- **Important symbols/configuration:** `uses_strace_`, `getlimits_`; `strace -e splice`; injected faults via `-e inject=...`; helpers `no_zero_copy`, `no_pipe`; timeout checks expecting `124`.
- **Dependencies:** `tests/init.sh`; Linux syscall tracing features (`strace` inject support), `timeout`, `head`, `tr`, `/dev/zero`.
- **Integration role:** Verifies performance-path robustness: repeated `splice` usage, proper diagnostics on injected `EIO`, and fallback to `write()` when zero-copy or `pipe2` fails.
- **Risks:** Environment-sensitive (kernel/strace feature matrix); conditional guards skip portions if capabilities unavailable.
- **Study notes:** Strong fault-injection test design; explicitly covers both input-side and output-side splice error cases (`when=3/4`) and ENOSYS/EMFILE fallback behavior.

