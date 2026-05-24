# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/chpasswd.test

Source group: `group-007638-f03de993864b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/chpasswd.test`

### Purpose
Regression/integration test for `chpasswd` in PAM-backed tooling: verifies that `chpasswd --crypt-method SHA512 -s 9000` updates user passwords using SHA-512 hashes with the requested round count (`9000`), without unintended changes to other account databases.

### Important symbols and configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: ensures relative paths resolve from test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging lifecycle:
  - `log_start ...`
  - `log_status ... "SUCCESS"/"FAILURE"`
- Environment/state guards:
  - `save_config`
  - `change_config`
  - `restore_config`
  - `trap '... restore_config' 0` to restore on exit/failure.
- Test action:
  - Pipes two credential lines into:
    - `chpasswd --crypt-method SHA512 -s 9000`
- Assertions:
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixtures.
  - Extra SHA-512 rounds check:
    - `grep nobody /etc/shadow | grep -q ':\$6\$rounds=9000\$'`

### Dependencies
- Runtime tools: `chpasswd`, `grep`, POSIX shell.
- Local test framework scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files under `config/etc/*` and `data/shadow`.
- PAM + shadow environment writable in test context.

### Integration role
Part of shadow utility test suite (`usertools/chpasswd-PAM`), validating crypt-method/round handling and guarding against collateral edits to account DB files. It verifies both behavioral correctness (hash format) and filesystem-level expected outputs.

### Risks and edge cases
- Hardcoded users (`nobody`, `lp`) assume fixtures/environment include them.
- Grep assertion checks only `nobody`; `lp` hash-round property is indirectly covered via fixture compare, not explicit pattern check.
- Strict fixture compare can be brittle if unrelated metadata/order changes in `/etc/*` outputs.
- Requires controlled test environment; running outside harness could affect real system files.

### Study notes
- `$6$` identifies SHA-512 crypt format; explicit `rounds=9000` token is key behavior under test.
- Trap pattern (`trap ... 0`, then clear with `trap '' 0`) is standard in this suite for cleanup safety.
- This test’s intent is dual: crypt parameter propagation and no unintended account DB drift.

