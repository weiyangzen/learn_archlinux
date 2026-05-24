# Research: sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/gpasswd.test

Source group: `group-005846-51409febdaaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/config.txt`

**Purpose**
- Defines the test fixture assumptions for `gpasswd` lock-password behavior on a group.
- Documents known credentials and required principal/group state before test execution.

**Important symbols / configuration**
- Commented fixture notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `no testsuite password`
- Required identity state:
  - `user foo, in group users`

**Dependencies**
- Consumed indirectly by shared test harness (`change_config`/fixture setup in common scripts).
- Relies on test environment being able to provision user/group entries matching this file.

**Integration role**
- Acts as declarative input for the `28_gpasswd_lock_password` test case setup.
- Ensures `/etc/{passwd,shadow,group,gshadow}` baseline aligns with later file comparisons.

**Risks**
- Comment-only credential notes can drift from actual harness behavior if common setup changes.
- If `foo` or `users` are not created exactly as documented, test may fail for setup reasons, not feature regressions.

**Study notes**
- Verify where `change_config` parses/uses this file to confirm which lines are authoritative vs documentation.
- Confirm whether passwords here are needed for this specific test or are inherited convention across suite.

---

### `sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/gpasswd.test`

**Purpose**
- End-to-end shell test validating `gpasswd -R users` locks the password of group `users` and only expected files change.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Harness hooks:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `gpasswd -R users`
- Assertions via `../../../common/compare_file.pl` against:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

**Dependencies**
- External command: `gpasswd`.
- Common test infrastructure scripts and Perl comparator.
- Privileged ability to modify and read system auth/group files in test sandbox.
- Fixture files under `config/` and `data/` directories.

**Integration role**
- Regression coverage for group-password lock semantics in Shadow’s `grouptools/gpasswd` suite.
- Encodes expected side effects: group/gshadow should match `data/*`, passwd/shadow should remain as fixture baseline.

**Risks**
- Direct interaction with `/etc/*` is high-impact if run outside isolated test environment.
- Trap on `EXIT` (`0`) is cleared only on success path; abrupt shell termination modes may still leave partial state.
- Test correctness depends heavily on fixture freshness; stale expected files can mask true behavior or create false failures.

**Study notes**
- Confirm what exact lock marker is expected in `data/group` and `data/gshadow` (e.g., `!`/`*` semantics).
- Review `compare_file.pl` behavior (strict byte compare vs normalized compare) to interpret failure sensitivity.
- Check sibling `gpasswd` tests for complementary unlock/permission scenarios and shared assumptions.

