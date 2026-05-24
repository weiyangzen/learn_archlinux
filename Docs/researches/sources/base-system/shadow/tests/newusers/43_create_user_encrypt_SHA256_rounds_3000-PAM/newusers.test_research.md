# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/newusers.test

Source group: `group-006763-4f5501cda820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/config.txt`

### Purpose
This file is empty in the provided snapshot, so it contributes no direct configuration values.

### Important symbols/configuration
No symbols or key-value settings are present.

### Dependencies
Likely consumed indirectly by the shared test harness (`../../common/config.sh`), but no concrete effect can be confirmed from this file alone.

### Integration role
Acts as a per-test config placeholder in this test directory layout. In this specific item, it provides no explicit overrides.

### Risks
An empty config can make test behavior depend on external defaults (harness logic, PAM/login settings, or environment), which can reduce determinism.

### Study notes
To confirm actual runtime config changes, inspect `../../common/config.sh` and any test-local `data/*` files used by `change_config`.

---

## FILE: `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/newusers.test`

### Purpose
End-to-end shell test verifying that `newusers` creates accounts with SHA256 password hashes using exactly `rounds=3000`, and that system account DB files match expected fixtures.

### Important symbols/configuration
- `set -e`: fail fast on command errors.
- Harness hooks:
  - `log_start`, `log_status` from `../../common/log.sh`
  - `save_config`, `change_config`, `restore_config` from `../../common/config.sh`
- Failure-safe cleanup:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Validation checks:
  - `compare_file.pl` against fixture files: `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`
  - `sed` extract for rounds:  
    `^foo:\$5\$rounds=([0-9]*)\$...` (`$5$` = SHA256 crypt format)
  - Asserts `rounds == 3000`

### Dependencies
- External tools/binaries: `newusers`, `sed`, `grep`, shell utilities.
- Test harness scripts in `../../common/`.
- Fixture inputs in `data/`.
- Requires writable/readable `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` (privileged/integration test context).

### Integration role
This is a regression/integration test in Shadow’s `newusers` test suite, specifically targeting hash algorithm/round-count behavior under the `-PAM` scenario and consistency of account database side effects.

### Risks
- Printed command and executed command differ:
  - Echo: `newusers -c SHA256 -s 3000 ...`
  - Actual run: `newusers data/newusers.list`
  This can mislead debugging and suggests reliance on external config rather than CLI flags.
- Heavy dependence on system state and privileges; fragile outside controlled test environments.
- If cleanup trap is bypassed by abnormal termination, system files may remain modified.

### Study notes
- Verify where SHA256/rounds are really configured (`change_config` vs CLI).
- Cross-check `data/newusers.list` and expected `data/shadow` to understand hash-format expectations.
- Confirm whether PAM or login.defs controls rounds in this `-PAM` variant.

