# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/newusers.test

Source group: `group-006748-0b73582b0f35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/config.txt`

- **Purpose**: Placeholder per-test configuration file for this test case directory; currently empty.
- **Important symbols/configuration**: None defined in this file.
- **Dependencies**: Indirect only. The test harness (`config.sh`, `change_config`, `save_config`) may look for `config.txt` by convention.
- **Integration role**: Serves as a potential override point for test-specific config without modifying the test script.
- **Risks**: Empty content means behavior depends entirely on shared defaults; if shared defaults change, this test may change behavior without local visibility.
- **Study notes**: Verify in `tests/common/config.sh` whether empty `config.txt` is intentionally supported and what default config mutations are applied.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/newusers.test`

- **Purpose**: End-to-end regression test that `newusers` can create accounts with SHA256-encrypted passwords.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared config/log helpers.
  - `save_config` / `restore_config`: snapshot and restore system account files.
  - `trap '...; restore_config' 0`: ensures cleanup and failure logging on exit.
  - `change_config`: applies test environment config before execution.
  - `newusers -c SHA256 data/newusers.list`: core action under test.
  - `compare_file.pl` checks `passwd`, `group`, `shadow`, `gshadow` against expected fixtures.
- **Dependencies**:
  - External command: `newusers` from shadow-utils.
  - Shared test helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture inputs/expected outputs under `data/`.
  - Writable `/etc/{passwd,group,shadow,gshadow}` in test environment (likely isolated/chroot/container).
- **Integration role**: Part of shadow’s `newusers` test matrix validating crypto selection behavior (`-c SHA256`) and full account database side effects, not just shadow hash format.
- **Risks**:
  - Highly environment-sensitive due to direct `/etc/*` mutation.
  - Assumes deterministic file ordering/content in generated account files.
  - `set -e` + shared helper behavior can hide which exact step failed unless logs are detailed.
- **Study notes**:
  - Confirm what `change_config` toggles (e.g., PAM/ENCRYPT_METHOD defaults) to understand why explicit `-c SHA256` is still needed.
  - Inspect `data/newusers.list` and `data/shadow` to verify expected SHA256 hash prefix/format and salt handling.
  - Compare with sibling tests for other algorithms (e.g., SHA512/MD5/YESCRYPT) to map coverage and consistency.

