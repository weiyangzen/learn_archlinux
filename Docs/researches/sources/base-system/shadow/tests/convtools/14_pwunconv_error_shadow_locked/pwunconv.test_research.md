# Research: sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/pwunconv.test

Source group: `group-005067-92eaaa0e3cd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/config.txt`

### Purpose
Defines test fixture intent for a `pwunconv` failure-path case where shadow conversion should be blocked by a lock.

### Important symbols / configuration
- Comments document expected account state:
  - No testsuite password.
  - Root and `myuser` passwords are set (plaintext hints only in comments).
- Key fixture rule:
  - `group foo with a password, not in gshadow`
  - This creates a deliberate passwd/group ↔ shadow/gshadow asymmetry relevant to conversion tools.

### Dependencies
- Consumed by shared test setup (`change_config` from common harness) to materialize `/etc/*` test files.
- Implicitly depends on other fixture files under `config/etc/` used later for file comparisons.

### Integration role
- Provides initial system-account data shape for `14_pwunconv_error_shadow_locked`.
- Ensures post-failure integrity checks compare against a known pre-conversion baseline.

### Risks
- Commented plaintext password hints could be misread as active credentials (they are fixture metadata).
- If fixture generation logic changes, this text may drift from actual `config/etc/*` contents.

### Study notes
- Verify how `change_config` parses this format (free-form vs strict directives).
- Check whether “group with password not in gshadow” is required for this specific lock test, or inherited from generic convtools scenarios.

---

## FILE: `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/pwunconv.test`

### Purpose
Validates `pwunconv` behavior when `/etc/shadow` is locked: command must fail with the expected exit code and error message, and must not modify account databases.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Trap on exit:
  - Logs failure, restores config, removes `/etc/shadow.lock` unless cleared at success.
- Core assertions:
  - Create `/etc/shadow.lock`
  - Run `pwunconv 2>tmp/pwunconv.err`, expect failure (`status=5`)
  - `diff -au data/pwunconv.err tmp/pwunconv.err` for exact stderr check
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture files using `compare_file.pl`

### Dependencies
- Runtime tools: `pwunconv`, `diff`, `touch`, `rm`, shell.
- Test infra: common scripts and `../../common/compare_file.pl`.
- Test data: `data/pwunconv.err`, `config/etc/{passwd,group,shadow,gshadow}`.
- Requires privileges to manipulate `/etc/shadow.lock` and read/write `/etc/*` test targets.

### Integration role
- One negative-path test in shadow `convtools` suite, specifically lock-handling robustness.
- Guards contract that lock contention returns a stable exit status/message and preserves file integrity.

### Risks
- Hard-coded expected exit code `5` may break if upstream error-code mapping changes.
- Exact stderr diff is locale/message-text sensitive.
- Uses real `/etc` paths; correctness relies on harness isolation to avoid host damage.
- Trap starts as failure-by-default; interrupted runs depend on trap reliability for cleanup.

### Study notes
- Confirm `pwunconv` documented exit-code semantics for lock errors.
- Review `data/pwunconv.err` to understand strictness of message matching.
- Check whether tests run in chroot/container in CI; if not, this is high-risk outside controlled environments.

