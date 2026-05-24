# Research: sources/base-system/util-linux/tests/ts/prlimit/pidfd_ino

Source group: `group-009485-0128a538174e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/prlimit/pidfd_ino`

**Purpose**
- Regression/feature test for `prlimit` targeting a process via **pidfs inode-style identifier** (`--pid "$pidino"`), not plain numeric PID.
- Validates that `RLIMIT_NOFILE` can be updated on the current shell process when addressed through that format.

**Important symbols/configuration**
- `TS_TOPDIR`, `TS_DESC`: test harness metadata.
- `. "$TS_TOPDIR/functions.sh"` + `ts_init`, `ts_finalize`: util-linux ts framework lifecycle.
- `ts_kernel_ver_lt 6 9` + `TS_KNOWN_FAIL="yes"`: marks expected failure on kernels older than 6.9 (pidfs availability assumption).
- `TS_CMD_PRLIMIT`, `TS_CMD_GETINO`: required test binaries checked via `ts_check_test_command`.
- `pid=$$`, `pidino="$("$TS_CMD_GETINO" -p $pid)"`: derive inode-form process identifier.
- `new_rlimit_nofile_val="$((num_open_fds * 3))"` and `--nofile="$new_rlimit_nofile_val":`: sets soft NOFILE limit (hard left unchanged).
- `ulimit -n` comparison drives pass/fail.

**Dependencies**
- Bash, `/proc` filesystem, `find`, `wc`.
- util-linux test harness (`functions.sh`).
- Kernel behavior for pidfs/pidfd inode addressing (not just userland tool behavior).

**Integration role**
- Lives in `tests/ts/prlimit`, extending coverage for newer kernel-facing process address formats.
- Uses standard ts logging (`TS_OUTPUT`, `TS_ERRLOG`) and failure signaling (`ts_failed`), so it fits CI/reporting conventions of util-linux tests.

**Risks / fragility**
- Kernel gate is version-based only; distro backports could make this heuristic imperfect.
- `num_open_fds` is runtime-sensitive; FD count can vary slightly during command execution.
- If hard limit is unexpectedly low, `--nofile=<val>:` may fail despite test intent.
- Behavior depends on `getino -p` output format matching what `prlimit --pid` accepts.

**Study notes**
- This test checks both parsing/target resolution (`pidino`) and effective limit mutation on a live process.
- `TS_KNOWN_FAIL` indicates “expected fail” semantics rather than skip, useful for tracking kernel capability gaps over time.

