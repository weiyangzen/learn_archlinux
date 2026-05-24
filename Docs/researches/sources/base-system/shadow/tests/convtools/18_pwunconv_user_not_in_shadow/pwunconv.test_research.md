# Research: sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/pwunconv.test

Source group: `group-005078-64d571ca4aaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/config.txt`

**Purpose**
- Declares the fixture scenario for this test case: user `foo` has a password entry but is absent from the shadow database.

**Important symbols / configuration**
- Single-line scenario descriptor:
  - `user foo with a password, not in shadow`
- Acts as human-readable metadata for the test setup rather than executable logic.

**Dependencies**
- Indirectly depends on the test harness that interprets this case directory and prepares `config/` + `data/` fixtures.

**Integration role**
- Documents the edge case being validated by `pwunconv.test`: `pwunconv` should not fail when `/etc/passwd` contains a user not present in `/etc/shadow`.

**Risks**
- No machine-enforced structure; if scenario text drifts from real fixture data, documentation and behavior can diverge.

**Study notes**
- Use this file to quickly identify the intended corner case before reading shell/harness code.


### FILE: `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/pwunconv.test`

**Purpose**
- End-to-end regression test ensuring `pwunconv` succeeds and produces expected account files when a passwd user is missing from shadow.

**Important symbols / configuration**
- `set -e`: fail-fast behavior.
- `log_start`, `log_status`: standardized test logging.
- `save_config`, `change_config`, `restore_config`: harness-controlled mutation/rollback of system account files.
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - guarantees rollback and failure logging unless success path clears trap.
- Core command under test:
  - `pwunconv`
- Assertions:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl config/etc/group /etc/group`
  - `test ! -f /etc/shadow`
  - `compare_file.pl config/etc/gshadow /etc/gshadow`

**Dependencies**
- Shared harness scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- System tool under test: `pwunconv` (from shadow utilities).
- Test fixture files in `data/` and `config/etc/`.

**Integration role**
- Validates convtools behavior in a non-ideal account-state edge case.
- Confirms conversion removes `/etc/shadow` and migrates/keeps other NSS files as expected.
- Helps prevent regressions where missing shadow entries cause hard failure or inconsistent file outputs.

**Risks**
- Operates on `/etc/*` paths via harness redirection/setup; misconfigured harness could touch real system state.
- Assertions are file-level comparisons; they may miss subtle semantic issues not reflected in fixture snapshots.
- Relies on fixture correctness; stale fixtures can produce false confidence.

**Study notes**
- Key behavior being tested is “no failure” plus exact post-state, not just command exit code.
- The success path explicitly calls `restore_config` and disables trap (`trap '' 0`), showing careful cleanup discipline in this suite.

