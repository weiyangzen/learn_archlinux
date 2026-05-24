# Research: sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/usermod.test

Source group: `group-007422-9cfc21cc02ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config.txt`

**Purpose**
- Declares precondition for the test scenario: user `foo` must already exist.

**Important symbols/configuration**
- `user foo exists.` is a fixture requirement consumed by the surrounding test harness (not by shell directly in this file).

**Dependencies**
- Depends on the shadow test framework’s config parser/fixture loader to materialize or verify user `foo` before `usermod.test` runs.

**Integration role**
- Serves as scenario metadata so the test script can safely run `usermod -c ... foo` without creating the user in-script.

**Risks**
- If harness parsing semantics change, this plain-text directive may be ignored silently.
- If user provisioning drifts, later assertions in `usermod.test` can fail for reasons unrelated to lock behavior.

**Study notes**
- This file is intentionally minimal; behavior is defined by harness conventions outside the provided snippet.

---

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/usermod.test`

**Purpose**
- Regression/behavior test for: `usermod -c` should **not** require `/etc/gshadow` lock handling when only changing passwd comment data.

**Important symbols/configuration**
- `set -e`: abort on first command failure.
- `log_start` / `log_status`: structured test logging.
- `save_config` / `change_config` / `restore_config`: test fixture setup/teardown from shared helpers.
- `trap '...; restore_config; rm -f /etc/gshadow.lock' 0`: fail-safe cleanup and failure status on exit.
- `touch /etc/gshadow.lock`: simulates locked gshadow state.
- `usermod -c "new comment" foo`: operation under test.
- `compare_file.pl` checks:
  - `/etc/passwd` changed as expected (`data/passwd` baseline).
  - `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged (`config/etc/*` baselines).

**Dependencies**
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- System tools and files: `usermod`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, lock file path `/etc/gshadow.lock`.
- Requires privilege sufficient to edit account databases.

**Integration role**
- Part of shadow’s usertools test suite validating operation-specific lock scope.
- Confirms that passwd-only mutations do not incorrectly block on gshadow locking, guarding against over-broad locking checks in `usermod`.

**Risks**
- Test mutates real `/etc/*` paths; relies heavily on harness isolation and restoration correctness.
- `trap ... 0` marks failure by default, then disabled at end (`trap '' 0`) only on success; unexpected early exits are safe but noisy if cleanup helpers fail.
- Environment-sensitive: concurrent account-management activity could produce flaky comparisons.
- Assumes lock simulation via `/etc/gshadow.lock` matches production lock-detection logic.

**Study notes**
- Core assertion is indirect: success of `usermod -c` while gshadow lock exists, plus no unintended writes to group/shadow/gshadow.
- Good candidate to pair with opposite-path tests (operations that *should* require gshadow lock) when mapping lock policy coverage.

