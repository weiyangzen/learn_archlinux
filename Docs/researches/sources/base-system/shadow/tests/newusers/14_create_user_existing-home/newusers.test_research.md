# Research: sources/base-system/shadow/tests/newusers/14_create_user_existing-home/newusers.test

Source group: `group-006650-340b12ff2c84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config.txt`

### Purpose
Empty per-test config override file. In this test case, behavior relies on default/shared test configuration from common harness scripts rather than local key-value overrides.

### Important symbols/configuration
- No entries are defined.
- Effective config is therefore inherited from:
  - `../../common/config.sh` (`save_config`, `change_config`, `restore_config` flow).

### Dependencies
- Indirect dependency on the shared config loader logic in the test harness.
- The file’s existence may still be part of expected test directory structure/conventions.

### Integration role
- Acts as a “no-op override” in this scenario, signaling that test-specific config mutations are unnecessary.
- Keeps this case aligned with other `newusers` test folders that may include populated `config.txt`.

### Risks
- If harness semantics require explicit keys and silently change defaults over time, an empty file could mask config drift.
- Future contributors may assume omission was accidental rather than intentional.

### Study notes
- Verify in `common/config.sh` whether empty `config.txt` is intentionally supported and whether missing vs empty behavior differs.


## FILE: `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/newusers.test`

### Purpose
End-to-end regression test asserting `newusers` can create an account when the target home directory already exists.

### Important symbols/configuration
- `set -e`: fail-fast on command errors.
- `trap ... 0`: exit trap used for failure logging and cleanup; trap is updated after creating `/tmp/test-newusers` to include directory removal.
- Harness functions:
  - `log_start`, `log_status` from `../../common/log.sh`
  - `save_config`, `change_config`, `restore_config` from `../../common/config.sh`
- Core command under test:
  - `newusers data/newusers.list`
- State validation:
  - `../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `stat --printf ... | sort` + `diff` against `data/home_ls-a`

### Dependencies
- Shell tooling: `sh`, `test`, `mkdir`, `rm`, `stat`, `sort`, `diff`.
- Test harness scripts and Perl comparator utility.
- Fixture files under `data/` (`newusers.list`, expected account db files, expected home listing).
- Writable/system test environment that allows editing `/etc/{passwd,group,shadow,gshadow}` (likely isolated test root/chroot).

### Integration role
- Validates a specific `newusers` edge case in the broader shadow test suite: pre-existing home directory handling.
- Confirms both identity database updates and home-directory ownership/content expectations.
- Provides cleanup to avoid contaminating subsequent tests.

### Risks
- Operates on real `/etc/*` paths; unsafe outside isolated test env.
- Uses hardcoded `/tmp/test-newusers`; potential collision with concurrent runs or stale artifacts.
- `stat /tmp/test-newusers/* /tmp/test-newusers/.*` can be shell/glob sensitive; hidden-entry handling may vary slightly across environments.
- Trap redefinition is correct but subtle; maintenance changes could break cleanup ordering.

### Study notes
- Inspect `data/newusers.list` to confirm flags/options driving “existing home” behavior.
- Confirm how `change_config` redirects account files (or does not) to ensure host safety.
- Compare with neighboring `newusers` tests to map scenario coverage boundaries (non-existing home, ownership mismatch, create-home flags).

