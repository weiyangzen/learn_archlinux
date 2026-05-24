# Research: sources/base-system/shadow/tests/split_groups/01_useradd_split_group/useradd.test

Source group: `group-006905-e8c1f3871783`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config.txt`

- **Purpose**: Documents the fixture assumptions for this test case (accounts/password hints and initial group membership context).
- **Important symbols/configuration**:
  - Commented credentials for `root` and `myuser` (likely for test harness login/setup use).
  - Explicit state note: `user foo, in group users`.
- **Dependencies**:
  - Indirectly consumed by the surrounding shadow test harness; this file is metadata-like and has no executable logic.
- **Integration role**:
  - Provides human-readable baseline context for `01_useradd_split_group`, helping interpret expected `/etc/{passwd,group,shadow,gshadow}` diffs.
- **Risks / caveats**:
  - Passwords are in plaintext comments; acceptable for isolated test fixtures, unsafe if reused outside test environments.
  - If fixture state drifts from these notes, debugging becomes misleading.
- **Study notes**:
  - Treat as scenario documentation, not authoritative runtime config unless referenced by harness scripts.

### `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/useradd.test`

- **Purpose**: End-to-end regression test that verifies `useradd -G foo foo3` correctly updates account/group databases when adding a user to an existing group in this split-group scenario.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on command errors.
  - `log_start` / `log_status`: standardized test reporting.
  - `save_config`, `change_config`, `restore_config`: fixture lifecycle hooks from shared test utilities.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
  - Validation calls:
    - `compare_file.pl data/passwd /etc/passwd`
    - `compare_file.pl data/group /etc/group`
    - `compare_file.pl data/shadow /etc/shadow`
    - `compare_file.pl data/gshadow /etc/gshadow`
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Perl comparator: `../../common/compare_file.pl`.
  - System tool under test: `useradd`.
  - Golden outputs under local `data/`.
- **Integration role**:
  - Acts as a scenario-specific test node within shadow’s split-group test suite, asserting full-file correctness after user creation.
- **Risks / caveats**:
  - Operates on `/etc/*`; requires isolated test environment and elevated privileges.
  - Full-file comparisons are strict; benign formatting/order differences could fail tests.
  - Cleanup reliability depends on trap execution path and correctness of `restore_config`.
- **Study notes**:
  - Read alongside expected files in `data/` to understand exact mutation semantics.
  - The log string (“group with a full line”) signals this case targets edge behavior around group entry capacity/splitting.

