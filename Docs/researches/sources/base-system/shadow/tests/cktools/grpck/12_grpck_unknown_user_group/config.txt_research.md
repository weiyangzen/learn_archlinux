# Research: sources/base-system/shadow/tests/cktools/grpck/12_grpck_unknown_user_group/config.txt

Source group: `group-004870-9376d54dcb55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/12_grpck_unknown_user_group/config.txt`

- **Purpose**: Defines test fixture metadata for this case: a user `foo` and a group scenario described as “with typo in group”.
- **Important symbols/configuration**:
  - `user foo`
  - `group foo with typo in group` (implies group member typo, later validated as `foo2` in the expect script).
- **Dependencies**: Consumed by the surrounding test harness (`save_config`/`change_config` flow in `grpck.test`) to materialize `/etc/*` test state.
- **Integration role**: Encodes the scenario “group references non-existent user” for `grpck`.
- **Risks**:
  - Free-form wording (“with typo in group”) can be brittle if parsers depend on exact phrase conventions.
  - Fixture intent and actual bad token (`foo2`) are split across files, increasing cognitive load.
- **Study notes**: Cross-read with `data/group` (not shown here) to confirm exactly how `foo2` is injected.

---

### `sources/base-system/shadow/tests/cktools/grpck/12_grpck_unknown_user_group/grpck.exp`

- **Purpose**: Drives interactive `grpck` session via Expect and asserts prompt/output behavior for unknown group member remediation.
- **Important symbols/configuration**:
  - `set timeout 2`: short interaction timeout.
  - `expect_after default { ... FAIL ... exit 1 }`: global failure handler.
  - Asserts output: `group foo: no user foo2`.
  - Responds `yes` to `delete member 'foo2'?`.
  - Verifies success message: `grpck: the files have been updated`.
  - Verifies shell `$?` equals `2`.
- **Dependencies**:
  - `expect` runtime.
  - `/bin/sh` and `grpck` available in PATH.
  - Root prompt expectation (`expect "# "`) depends on running as UID 0.
- **Integration role**: Behavioral assertion layer for `grpck` interactive repair path and return code contract.
- **Risks**:
  - Hard-coded prompt matching (`# `) and exact strings are locale/output-format sensitive.
  - Timeout of 2s may be flaky on slow CI environments.
  - Exit code expectation (`2`) is strict; upstream semantic changes would break test.
- **Study notes**: This script validates both user-visible diagnostics and state-change confirmation, not just command exit status.

---

### `sources/base-system/shadow/tests/cktools/grpck/12_grpck_unknown_user_group/grpck.test`

- **Purpose**: Orchestrates end-to-end test setup, execution, file integrity checks, and cleanup for this `grpck` case.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - trap failure cleanup: `trap '... restore_config' 0`
    - `change_config`
    - run `./grpck.exp`
    - compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`
    - `log_status ... SUCCESS`, `restore_config`, clear trap.
- **Dependencies**:
  - Common test framework scripts/functions (`log_start`, `log_status`, config mutators).
  - Perl comparator script `../../../common/compare_file.pl`.
  - Test fixture files under `config/` and `data/`.
- **Integration role**: Connects scenario fixture + interactive test to repository-wide cktools validation pattern, and ensures only intended database file changes occur (`/etc/group` updated, others unchanged).
- **Risks**:
  - Modifies system account files (`/etc/*`): requires strict isolation; dangerous outside controlled test env.
  - `set -e` + trap pattern is robust, but partial failures before `restore_config` could still be disruptive if trap behavior is altered.
  - Coupling to exact expected filesystem snapshots can cause brittle failures when baseline fixtures evolve.
- **Study notes**: Key assertion model is “`grpck` repairs group membership only”; unchanged passwd/shadow/gshadow checks enforce non-regression scope.

