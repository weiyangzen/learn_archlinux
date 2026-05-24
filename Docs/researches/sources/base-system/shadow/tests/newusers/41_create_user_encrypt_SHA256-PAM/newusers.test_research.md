# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/newusers.test

Source group: `group-006749-a0f685ba0d64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config.txt`

### Purpose
Per-test configuration input file for this `newusers` SHA256+PAM scenario.

### Important symbols / configuration
- File content is empty in the provided snapshot.
- No explicit test-local config values are defined here.

### Dependencies
- Implicitly depends on whichever loader reads `config.txt` in this test framework (not shown in snippet).
- Effective behavior likely falls back to defaults from shared test helpers.

### Integration role
- Acts as an optional override point in the test directory structure.
- In this case, contributes no direct overrides, so test behavior is driven by shared scripts and fixture data.

### Risks
- Empty config can hide assumptions: test behavior may shift if shared defaults change.
- Harder to audit exact crypt/hash policy for this case from this file alone.

### Study notes
- To understand SHA256 enforcement in this case, inspect `../../common/config.sh`, `change_config`, and fixture data rather than this file.

---

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/newusers.test`

### Purpose
End-to-end test verifying `newusers` can create users and produce expected account databases when SHA256 password encryption is configured via PAM/test setup.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative to test directory.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging and lifecycle:
  - `log_start ...`
  - `save_config`
  - `trap 'log_status ... FAILURE; restore_config' 0`
  - `log_status ... SUCCESS`
  - `restore_config`
- Config mutation:
  - `change_config`
- Test action:
  - `newusers data/newusers.list`
- Assertions via fixture comparison:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl data/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

### Dependencies
- System tool: `newusers`.
- Perl helper: `../../common/compare_file.pl`.
- Shared shell helpers from `../../common/*.sh`.
- Fixture files under `data/` (`newusers.list`, expected `passwd/group/shadow/gshadow`).
- Writable/isolated `/etc/*` test environment.

### Integration role
- Part of shadow’s test suite for `newusers` password-hash behavior under PAM.
- Validates both user/group creation and shadow/gshadow crypt output against canonical fixtures.

### Risks
- Operates on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`; unsafe outside controlled test isolation.
- Correct cleanup depends on trap + `restore_config`; abrupt termination outside shell trap path may leave modified state.
- Test reliability depends on deterministic hash/config behavior from `change_config` and PAM stack.

### Study notes
- SHA256 expectation is implied by test name/log string; exact enabling mechanism is in `change_config`/shared config, not in this file.
- Primary verification oracle is fixture equality, so fixture provenance and hash format in `data/shadow` are critical for understanding intended behavior.

