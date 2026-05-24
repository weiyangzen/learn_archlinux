# Research: sources/base-system/shadow/tests/failures/grpck/01_grpck_system_group_open_failure/grpck.test

Source group: `group-005323-3efbf656ea84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/grpck/01_grpck_system_group_open_failure/config.txt`

**Purpose**
- Defines minimal test account/group fixture input for this failure scenario.

**Important symbols / configuration**
- `group foo, GID 1000`: creates a single group entry used by test setup (`change_config` flow in test harness).

**Dependencies**
- Consumed indirectly by shared test harness scripts (`common/config.sh`) that materialize `/etc/group` and related files for test execution.

**Integration role**
- Provides deterministic baseline state so the test can isolate the failure cause to file-open failure injection, not malformed data.

**Risks**
- If parser expectations for this format change, fixture may stop producing intended `/etc/group` content.
- Minimal fixture may miss edge behavior involving multiple groups or system group semantics.

**Study notes**
- This file is purely data; behavior is driven by harness + `grpck.test`.
- Verify how `save_config/change_config/restore_config` interpret this DSL when studying related cases.

---

### FILE: `sources/base-system/shadow/tests/failures/grpck/01_grpck_system_group_open_failure/grpck.test`

**Purpose**
- Regression/failure test ensuring `grpck` reports an error and exits with the expected status when `/etc/group` cannot be opened for read/write.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failure.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup + failure logging on exit.
- `LD_PRELOAD=../../../common/open_RDWR_failure.so FAILURE_PATH=/etc/group grpck`: fault injection hook forcing open failure for the target path.
- Expected exit code: `test "$status" = "3"`.
- Expected stderr validation: `diff -au data/grpck.err tmp/grpck.err`.
- Integrity checks post-failure via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Fault injector shared object: `open_RDWR_failure.so`.
- Golden output file: `data/grpck.err`.
- File comparison utility: `../../../common/compare_file.pl`.
- External binary under test: `grpck`.

**Integration role**
- Part of shadow’s failure-suite coverage for `grpck`.
- Confirms both user-visible diagnostics and non-destructive behavior under I/O failure conditions.
- Uses shared setup/teardown conventions compatible with repository-wide test orchestration.

**Risks**
- `LD_PRELOAD` behavior is libc/platform dependent; brittle across environments.
- Exit code contract (`3`) is strict; upstream semantic changes will fail test even if behavior is otherwise acceptable.
- Exact stderr diff is sensitive to message wording/localization changes.
- Relies on trap/`set -e` interplay; subtle shell behavior differences could affect cleanup/reporting.

**Study notes**
- Key pattern: inject failure, assert exit status + stderr, then assert no file mutation.
- Good reference for other negative-path tests that need deterministic syscall fault simulation.
- Investigate `open_RDWR_failure.so` implementation to understand exact syscall interception scope.

