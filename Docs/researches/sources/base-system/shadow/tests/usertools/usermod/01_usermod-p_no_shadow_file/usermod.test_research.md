# Research: sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/usermod.test

Source group: `group-008017-3386b3eccf0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config.txt`

### Purpose
Defines the initial account fixture for this test scenario: two existing users (`foo`, `foo2`) with fixed UIDs (`1000`, `1001`).

### Important Symbols / Configuration
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`

This is declarative test input, not executable logic.

### Dependencies
- Consumed by the surrounding shadow test harness (`change_config`/fixture setup in the test script and shared helpers).
- Assumes fixture parser understands this plain-text format.

### Integration Role
Provides deterministic preconditions so `usermod -p ... foo` can run against a known user without relying on host state.

### Risks
- If fixture parsing rules change, this file may silently become ineffective.
- Hardcoded UIDs can conflict with other test assumptions if reused outside isolated environments.

### Study Notes
- Keep this file aligned with expected baseline files under `config/etc/*` and `data/*`.
- Minimal fixture scope improves test isolation and readability.

---

## FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/usermod.test`

### Purpose
Regression/behavior test verifying `usermod -p` works even when `/etc/shadow` is absent, and only expected files are modified.

### Important Symbols / Configuration
- Shell strictness: `set -e` (fail fast).
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure safety:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `rm -f /etc/shadow`
  - `usermod -p foopass foo`
- Assertions:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl config/etc/group /etc/group`
  - `test ! -f /etc/shadow`
  - `compare_file.pl config/etc/gshadow /etc/gshadow`

### Dependencies
- `usermod` binary from shadow toolset.
- Test harness shell libs and `compare_file.pl`.
- Fixture files under `config/` and `data/`.
- Requires permission to manipulate `/etc/*` inside the test environment.

### Integration Role
Acts as one focused test case in the `usermod` test suite, validating behavior in a nonstandard but possible system state (missing shadow file).

### Risks
- Uses `usermod -p foopass` literal value; semantics depend on platform/build expectations (plaintext vs hash handling in implementation/tests).
- Direct `/etc` mutation is dangerous outside isolated sandbox/chroot.
- Trap on `EXIT` is intentionally cleared at success (`trap '' 0`); if altered, cleanup/reporting behavior may regress.

### Study Notes
- This test checks both action success and no unintended side effects on `group`/`gshadow`.
- The key invariant is: passwd changes as expected, shadow remains absent.

