# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/chgpasswd.test

Source group: `group-005710-def2c15ccbf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/chgpasswd.test`

- **Purpose**
  - Verifies `chgpasswd` with `--crypt-method SHA256 -s 900` produces SHA-256 hashes with an enforced minimum of **1000 rounds**.
  - Confirms only expected account-password data changes occur, while `passwd`, `group`, and `shadow` stay aligned with golden fixtures.

- **Important symbols / configuration**
  - `set -e`: aborts immediately on command failure.
  - `log_start`, `log_status`: test lifecycle logging from `common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: sandbox/fixture setup-teardown from `common/config.sh`.
  - `trap '...; restore_config' 0`: ensures cleanup and failure logging on exit unless explicitly cleared.
  - Command under test:
    - `echo 'nogroup:test\nlp:test2' | chgpasswd --crypt-method SHA256 -s 900`
  - Assertion for minimum rounds:
    - `grep nogroup /etc/gshadow | grep -q ':\$5\$rounds=1000\$'`
    - `$5$` indicates SHA-256 crypt format.

- **Dependencies**
  - Shell test harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fixture comparator: `../../../common/compare_file.pl`.
  - System tools: `chgpasswd`, `grep`.
  - Fixture files: `config/etc/passwd`, `config/etc/group`, `config/etc/shadow`, `data/gshadow`.

- **Integration role**
  - Part of `shadow` grouptools/chgpasswd regression tests.
  - Specifically covers boundary behavior where requested rounds (`900`) are below expected minimum (`1000`), validating policy enforcement in generated hash metadata.

- **Risks / brittleness**
  - Assumes `nogroup` and `lp` exist and are represented as expected in test environment data.
  - `grep nogroup /etc/gshadow` can be sensitive if multiple matching lines or unexpected formatting appear.
  - Round-check is anchored to one account (`nogroup`), so it may not detect inconsistent behavior across all updated entries.

- **Study notes**
  - The test description and assertion imply a hard lower bound of 1000 rounds for SHA-256 despite a smaller requested value.
  - It validates both functional behavior (password update) and non-regression of unrelated account databases through fixture comparison.

