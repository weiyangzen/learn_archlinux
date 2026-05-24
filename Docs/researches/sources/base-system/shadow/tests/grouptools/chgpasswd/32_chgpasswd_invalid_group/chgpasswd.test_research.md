# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/chgpasswd.test

Source group: `group-005742-ba28c30d03fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/chgpasswd.test`

- **Purpose**: Negative test for `chgpasswd` in group mode (`grouptools` suite), verifying that an input line referencing a non-existent group causes failure and no account database files are modified.
- **Important symbols / configuration**:
  - `set -e`: fail-fast shell behavior.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports test harness helpers.
  - `save_config`, `change_config`, `restore_config`: snapshot/apply/rollback system files from `config/`.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees rollback on any exit path until success path disables trap.
  - Test payload piped to `chgpasswd`:
    - `nogroup:test`
    - `bar:bar2` (expected invalid group trigger)
    - `lp:test2`
  - Expected exit status: `1`.
  - Expected stderr fixture: `data/chgpasswd.err` via `diff -au`.
  - Immutability checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Runtime command: `chgpasswd`.
  - Harness scripts: `tests/common/config.sh`, `tests/common/log.sh`, `tests/common/compare_file.pl`.
  - Local fixtures: `config/etc/*`, `data/chgpasswd.err`.
  - Requires privileges to copy to `/etc/*`.
- **Integration role**: Acts as an atomic rollback/validation test in the shadow test suite; confirms transactional behavior (“changes ignored”) when one entry is invalid in a batch.
- **Risks / fragility**:
  - Exact stderr diff is locale/version-sensitive; message wording changes will fail test.
  - Comment/rationale text says “users exist” but failure condition is missing **group**; naming mismatch may confuse maintainers.
  - Depends on being run in controlled environment (writes real `/etc/*` then restores).
- **Study notes**:
  - This case specifically validates all-or-nothing behavior, not partial success.
  - `config.sh` also sanitizes `/root/.bashrc`/`.profile` in `save_config`, indicating CI environment hardening around these tests.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config.txt`

- **Purpose**: Present but empty metadata/config marker file for this test case directory.
- **Important symbols / configuration**: None (0-byte file).
- **Dependencies**: None directly.
- **Integration role**: Likely conventional placeholder used by suite tooling or for per-test overrides when needed; no active effect in current state.
- **Risks / fragility**:
  - Empty file can create ambiguity if readers expect documented per-test parameters.
- **Study notes**:
  - No executable logic or assertions here; all behavior is defined in `chgpasswd.test` plus `config/` and `data/` fixtures.

