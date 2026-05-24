# Research: sources/base-system/shadow/tests/usertools/04/01_useradd_add_user.test

Source group: `group-007322-73cec6763ed0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/04/01_useradd_add_user.test`

**Purpose**
- End-to-end regression test for `useradd` default behavior: creating a basic user entry (`test1`) and validating account database files.
- Verifies that no home directory is created in expected paths for this scenario.

**Important symbols / configuration**
- `set -e`: aborts on command failure.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness functions.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config`: snapshot/mutate/restore system account config state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup and failure reporting on exit unless disabled.
- `useradd test1`: core action under test.
- `../../common/compare_file.pl <expected> <actual>`: golden-file assertions for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Home checks:
  - `test -d /home/test1 && exit 1 || true`
  - `test -d /tmp/test1 && exit 1 || true`

**Dependencies**
- Shadow utilities (`useradd`) and writable system account databases.
- Test harness scripts under `../../common/`.
- Expected fixture files under `01_useradd_add_user/` (passwd/group/shadow/gshadow).
- Perl runtime for `compare_file.pl` (implied by `.pl`).

**Integration role**
- Part of `shadow/tests/usertools/04` suite, focused on user creation semantics.
- Confirms side effects across all key identity stores, not just command exit status.
- Uses harness-level config isolation to avoid persistent system mutation after test run.

**Risks / caveats**
- Hardcoded username `test1` can collide with pre-existing account if environment isolation is weak.
- Assumes specific filesystem/database state and deterministic UID/GID allocation matching fixture files.
- Writes/reads real `/etc/*` paths, so requires privileged and controlled test environment.
- Home-directory assertions are path-specific; nonstandard defaults elsewhere may fail this test.

**Study notes**
- This is a strong example of fixture-based validation for account tools.
- Cleanup logic is defensive: trap ensures restoration on failure; success path clears trap after explicit restore.
- To understand expected exact deltas, inspect fixture files in `01_useradd_add_user/`.

---

### FILE: `sources/base-system/shadow/tests/usertools/04/config.txt`

**Purpose**
- Human-readable credential notes for the test environment (commented metadata only).

**Important symbols / configuration**
- Contains only comments:
  - no testsuite password
  - root password hint
  - myuser password hint
- No executable/config-parsed directives are visible in this file content.

**Dependencies**
- None directly from shown content (not sourced by the shell test file provided).

**Integration role**
- Likely operator/reference documentation for running or debugging this test group manually.

**Risks / caveats**
- Embedded password hints (even commented) are sensitive if reused outside isolated test environments.
- Can become stale versus actual test VM/container setup.

**Study notes**
- Treat as environment annotation, not authoritative runtime config unless another harness component explicitly parses it.

