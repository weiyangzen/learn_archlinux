# Research: sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config.txt

Source group: `group-005327-d9d90182c771`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config.txt`

- **Purpose**: Minimal fixture defining one group entry (`foo`, GID `1000`) for this failure test scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: likely consumed by shared test setup (`change_config`) to materialize `/etc/group` test state.
- **Dependencies**:
  - Indirectly depends on the common test harness that parses/applies `config.txt`.
- **Integration role**:
  - Provides deterministic baseline group data so the test can isolate an *open failure* path rather than data-format issues.
- **Risks**:
  - Very sparse fixture; if harness expectations change (extra required users/groups), failures may become misleading.
- **Study notes**:
  - Confirm exact grammar/consumer for `config.txt` in `tests/common` to understand how this line maps into `/etc/group`.

---

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/grpck.test`

- **Purpose**: Verifies `grpck` behavior when it cannot open the group file, including exit code, error text, and no unintended file mutations.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - Sources: `../../../common/config.sh`, `../../../common/log.sh`.
  - `LD_PRELOAD=.../open_RDWR_failure.so` with `FAILURE_PATH=data/group`: injects open/read-write failure for target path.
  - Expected status: `3` (`test "$status" = "3"`).
  - Golden stderr comparison: `diff -au data/grpck.err tmp/grpck.err`.
  - Integrity checks via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Failure trap: `trap '... restore_config' 0`; reset on success.
- **Dependencies**:
  - Shared harness utilities (`config.sh`, `log.sh`, `compare_file.pl`).
  - Fault-injection shared object (`open_RDWR_failure.so`).
  - Expected-output fixture `data/grpck.err`.
  - Runtime `grpck` binary.
- **Integration role**:
  - Part of the `shadow` negative/failure test suite; guards regression in error handling and side-effect safety when file open fails.
- **Risks**:
  - Exit code `3` is hard-coded; upstream semantic changes could break test despite acceptable behavior changes.
  - Error message diff is exact; wording/localization changes can cause brittle failures.
  - `LD_PRELOAD`-based injection can be environment-sensitive (loader behavior, path resolution).
- **Study notes**:
  - Check `open_RDWR_failure.so` implementation to confirm failure mode (`open`, `openat`, flags) and whether it matches current `grpck` I/O path.
  - Validate whether stderr golden file is locale-neutral and if test runner enforces `LC_ALL=C`.

