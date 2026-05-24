# Research: sources/base-system/shadow/tests/su/13_su_child_success/config.txt

Source group: `group-006975-f962a6182b64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/13_su_child_success/config.txt`

### Purpose
Stores credential notes for this `su` test scenario; it documents expected passwords used by the test environment.

### Important symbols/configuration
- Only comments are present:
  - `# no testsuite password`
  - `# root password: rootF00barbaz`
  - `# myuser password: myuserF00barbaz`
- No active key/value config is defined in this file.

### Dependencies
- Indirect dependency on the test harness/environment that provisions users/passwords to match these notes.

### Integration role
- Companion metadata for `su.test`; helps humans/operators understand required account state before running the test.

### Risks
- Secrets-like values are embedded in plaintext comments (even if test-only).
- Drift risk if real test setup changes but this comment file is not updated.

### Study notes
- Treat as documentation, not executable config.
- Verify whether CI/test harness actually consumes this file or if it is purely informational.

---

## `sources/base-system/shadow/tests/su/13_su_child_success/su.test`

### Purpose
Shell test script validating `su` behavior in a “child success” case: it invokes `su -l myuser -c true` and expects success.

### Important symbols/configuration
- `set -e`: abort on command failure.
- `cd $(dirname $0)`: ensures relative path sourcing works.
- Sources shared helpers:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Logging/test lifecycle:
  - `log_start "$0" "su return failures of its child"`
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/failure marking.
- Core assertion path:
  - prints status text
  - runs `su -l myuser -c true`
  - if command succeeds, prints `OK`, logs `SUCCESS`, restores config, clears trap.

### Dependencies
- External helper scripts (`config.sh`, `log.sh`) for environment mutation and logging.
- Presence of `su` binary and user `myuser` with expected auth setup.
- Shell compatibility (`/bin/sh` semantics used by script and helpers).

### Integration role
- One test case inside shadow’s `su` testsuite; checks that `su` returns success when child command (`true`) succeeds.
- Uses shared config/log framework consistent with neighboring tests.

### Risks
- Test description text says “execute false...” but actual command is `true`; this mismatch can confuse maintenance/debugging.
- Authentication/environment assumptions are implicit; failures may reflect setup drift, not `su` regression.
- Trap on EXIT (`0`) is neutralized only at end; early non-fatal behavior changes could affect status reporting.

### Study notes
- Compare with sibling tests (likely child-failure variant) to confirm intended symmetry.
- Confirm what `change_config` mutates, since it directly affects reproducibility and security posture.

