# Research: sources/base-system/shadow/tests/failures/newusers/07_newusers_rename_group_failure/newusers.test

Source group: `group-005394-79e5cf6e0fc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/07_newusers_rename_group_failure/config.txt`

- **Purpose:** Provides initial group-state fixture for this failure test case.
- **Important symbols/config:** `group foo, GID 1000` defines a pre-existing group entry, likely to ensure `newusers` interacts with an existing group during the simulated write failure.
- **Dependencies:** Consumed by the test harness (`save_config`/`change_config` from shared scripts) to seed `/etc/group` test state.
- **Integration role:** Acts as baseline input for validating that failed `/etc/group` write does not corrupt or unexpectedly mutate group data.
- **Risks:** Minimal file content means behavior depends heavily on shared harness defaults; if parser expectations for this format change, fixture setup may silently fail.
- **Study notes:** Verify how `change_config` parses this declarative line and maps it into `config/etc/group`.

## FILE: `sources/base-system/shadow/tests/failures/newusers/07_newusers_rename_group_failure/newusers.test`

- **Purpose:** Negative test ensuring `newusers` reports and handles failure when writing group file (`/etc/group`) fails.
- **Important symbols/config:**
  - `set -e` for strict failure handling.
  - `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/group` injects rename/write failure.
  - Expects `newusers` exit status `1`.
  - Validates stderr with `diff -au data/newusers.err tmp/newusers.err`.
  - Verifies final system files with `compare_file.pl` against expected fixtures.
  - Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` guarantees cleanup/logging unless explicitly cleared.
- **Dependencies:**
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Failure injector: `../../../common/rename_failure.so`.
  - Validator: `../../../common/compare_file.pl`.
  - Local fixture files: `data/newusers.list`, `data/newusers.err`, `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.
- **Integration role:** Part of shadow’s failure-regression suite for `newusers`; confirms transactional/rollback expectations across passwd/group/shadow/gshadow when group-file update fails.
- **Risks:**
  - Environment-sensitive: relies on `LD_PRELOAD` behavior and libc/loader compatibility.
  - Hardcoded `/etc/*` targets require controlled test environment; unsafe outside isolated test root.
  - Exact stderr diff may be brittle across localization or message-format changes.
- **Study notes:** Key assertion is consistency after failure: passwd/shadow updated per expected fixture while group/gshadow remain at configured baseline, indicating intended partial/rollback semantics.

