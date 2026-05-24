# Research: sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/pwconv.test

Source group: `group-005441-9c6068eb0fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config.txt`

**Purpose**
- Provides minimal group database fixture input for this failure test case.

**Important symbols/configuration**
- `group foo, GID 1000`: declares one group entry used when test harness materializes `/etc/group` state.

**Dependencies**
- Consumed indirectly by shared test helpers (`save_config` / `change_config` flow in `pwconv.test`) that stage config fixtures into test `/etc/*` files.

**Integration role**
- Baseline identity/group state ensuring the `pwconv` failure being tested is about passwd rename/write handling, not missing group metadata.

**Risks**
- Very sparse fixture; if parser expectations change (format strictness), this line can become a hidden failure source unrelated to rename fault injection.

**Study notes**
- Treat as controlled fixture data, not executable logic.
- Verify exact fixture format expectations in surrounding `tests/common` scripts if extending this test family.

---

## `sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/pwconv.test`

**Purpose**
- Negative test validating that `pwconv` properly reports and handles a simulated failure when writing/renaming `/etc/passwd`.

**Important symbols/configuration**
- `set -e`: abort on unhandled command failures.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging/test lifecycle:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/passwd`
- Expected exit code:
  - `test "$status" = "3"`
- Output oracle:
  - `diff -au data/pwconv.err tmp/pwconv.err`
- File integrity checks:
  - `compare_file.pl` against `config/etc/{passwd,group,gshadow}` and `data/shadow`.

**Dependencies**
- Runtime tools: `pwconv`, `diff`, shell utilities.
- Harness artifacts: `rename_failure.so`, `compare_file.pl`, config/data fixture trees, common shell helper scripts.
- Requires ability to manipulate `/etc/shadow` and other `/etc/*` files in test environment (likely chroot/containerized harness).

**Integration role**
- Part of `shadow` test suite’s failure-mode coverage for `pwconv`.
- Confirms three things together:
  1. Error path is triggered via rename failure.
  2. User-facing error message matches expected stderr.
  3. System account files remain consistent after failure (including regenerated `/etc/shadow` expectation from fixture).

**Risks**
- Hard-coded expected status `3` may break if upstream error-code mapping changes.
- Exact stderr diff is brittle to wording/localization changes.
- Direct `/etc/*` operations are dangerous outside isolated test roots.
- `set -e` plus `&& exit 1 || { ... }` is intentional but subtle; refactors can accidentally alter control flow.

**Study notes**
- This test uses preload-based syscall behavior override rather than mocking `pwconv` internals, so it exercises near-real integration paths.
- The trap defaults to failure logging/restoration, then is cleared only on successful completion; good pattern to preserve cleanup semantics.

