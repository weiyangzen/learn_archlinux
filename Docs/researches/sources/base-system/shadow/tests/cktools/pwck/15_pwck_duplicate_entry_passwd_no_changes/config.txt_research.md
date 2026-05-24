# Research: sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config.txt

Source group: `group-004978-25de5f6803fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/config.txt`

- **Purpose**: Test fixture metadata for this case; it labels the scenario around a `user foo` and a group-related note.
- **Important symbols/config**:
  - `user foo`
  - `group foo with typo in group` (appears to be a human-readable description, not strict machine syntax in this snippet)
- **Dependencies**: Consumed indirectly by the surrounding test harness (`change_config`/config setup logic in shared scripts), though exact parser behavior is not shown here.
- **Integration role**: Declares the case context used to stage `/etc/*` files before running `pwck`.
- **Risks**:
  - The phrase “with typo in group” suggests intentionally malformed fixture data; interpretation depends on unseen harness logic.
  - If this file is parsed strictly, free-form wording could be brittle.
- **Study notes**: Verify how `common/config.sh` reads `config.txt` (key-value vs free-form directives), since this drives reproducibility of the test setup.

## `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/pwck.exp`

- **Purpose**: Expect script that drives interactive `pwck` behavior for duplicate passwd entries and confirms “no changes” when user declines deletions.
- **Important symbols/config**:
  - `set timeout 2` for short interaction windows.
  - `expect_after default { ... FAIL ... }` makes any unexpected output fail fast.
  - Expects two `"duplicate password entry"` prompts, answers `no` to both deletion questions.
  - Verifies `"pwck: no changes"` and shell exit status `2`.
- **Dependencies**:
  - `/usr/bin/expect`
  - `/bin/sh`
  - `pwck` binary and specific prompt text/output format.
- **Integration role**: Core behavioral assertion for this test case; validates interactive flow and return code semantics.
- **Risks**:
  - Highly string-fragile: exact prompt wording and spacing must match.
  - Assumes root shell prompt (`# `) after startup logic; prompt/environment variation can break the test.
  - `timeout 2` may cause flaky failures on slow systems.
- **Study notes**: Exit code `2` is a key expected contract here for detected issues with no applied fix.

## `sources/base-system/shadow/tests/cktools/pwck/15_pwck_duplicate_entry_passwd_no_changes/pwck.test`

- **Purpose**: Orchestrates setup, execution, and post-checks for the `pwck` duplicate-passwd/no-change scenario.
- **Important symbols/config**:
  - `set -e` for immediate failure on command errors.
  - Sources shared harness scripts: `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle: `save_config` → trap failure restore → `change_config` → run `./pwck.exp` → compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies.
  - Uses `compare_file.pl` to assert no file modifications.
- **Dependencies**:
  - Shared helper functions (`log_start`, `log_status`, `save_config`, `restore_config`, `change_config`)
  - Perl comparator script and prepared `config/etc/*` fixtures.
- **Integration role**: Wrapper test entrypoint used by the broader shadow test suite; ensures both behavior and filesystem invariants.
- **Risks**:
  - `log_start` message says `"grpck check unicity of users in passwd"` while test is for `pwck` (likely copy/paste inconsistency in logging).
  - Writes/compares real `/etc/*` via harness; requires controlled test environment and reliable cleanup (`trap` + `restore_config`).
- **Study notes**: Strong “no side effects” validation: even after duplicate detection prompts, all account database files must remain identical when user answers `no`.

