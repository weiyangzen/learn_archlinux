# Research: sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/chage.test

Source group: `group-004626-f3841fba64b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/chage.test`

**Purpose**
- End-to-end regression test for `chage` interactive mode, specifically validating behavior when date fields are set to `-1`.
- Confirms `chage` can create/update shadow-related data and that final system files match expected fixtures.

**Important Symbols / Configuration**
- `set -e`: aborts script on command failure.
- `save_config`, `change_config`, `restore_config`: imported test harness lifecycle functions.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on early exit.
- `./run.exp`: drives interactive prompts/answers.
- `compare_file.pl` checks:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- Expect driver script: `run.exp`.
- System binaries/files: `/usr/bin/chage`, `/etc/{passwd,group,shadow,gshadow}`.

**Integration Role**
- Fits as a scenario test under `tests/chage/...`, combining harness setup with interactive command automation and file-level postconditions.
- Verifies both command interaction and persistent account database effects.

**Risks**
- Prompt-text coupling: test assumes exact interactive prompt formats and defaults.
- Environment sensitivity: hard dependency on `/usr/bin/chage` path and fixture-controlled `/etc/*`.
- `set -e` + trap behavior means any comparator mismatch immediately marks failure (good for strictness, can reduce diagnostic depth).

**Study Notes**
- This test’s title (“creates a shadow entry if there were none”) should be read alongside expected `data/shadow` fixture for concrete output semantics.
- Cleanup discipline is strong: explicit success path resets trap and restores config.

---

## `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config.txt`

**Purpose**
- Minimal test environment seed declaring one group: `foo` with GID `1000`.

**Important Symbols / Configuration**
- Line: `group foo, GID 1000`.

**Dependencies**
- Consumed by the shared test harness (`config.sh` flow) during environment setup.

**Integration Role**
- Provides baseline account/group state required before running interactive `chage` scenario.

**Risks**
- Very sparse config; implicit assumptions about user `myuser1` and other defaults must come from harness/fixtures elsewhere.

**Study Notes**
- This file alone does not define user data; user/account provisioning is external to this snippet.

---

## `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/run.exp`

**Purpose**
- Automates `chage myuser1` interactive input sequence, including `-1` for “Last Password Change” and “Account Expiration Date”.

**Important Symbols / Configuration**
- `#!/usr/bin/expect`, `set timeout 5`.
- `spawn /usr/bin/chage myuser1`.
- Prompt-response pairs:
  - Min age: `13`
  - Max age: `14`
  - Last password change: `-1`
  - Warning: `9`
  - Inactive: `35`
  - Account expiration: `-1`
- `send -- "-1\r"` used for negative numeric input.
- Final `expect { eof ... default { FAIL; exit 1 } }`, then `PASS`.

**Dependencies**
- Expect runtime and regex prompt matching.
- `chage` interactive prompt text/default values (e.g., `0`, `99999`, `2005-07-27`, `-1`, `7`).

**Integration Role**
- Acts as the interactive driver used by `chage.test`; determines exact user inputs for the scenario before file comparisons.

**Risks**
- Fragile regexes tied to prompt wording and default values; locale/version changes can break test.
- Comment notes regex escaping limitations around brackets, indicating known maintainability pain.
- Short timeout (`5s`) could cause intermittent failures on slow environments.

**Study Notes**
- The key behavior under test is acceptance/handling of `-1` date semantics in interactive mode, not just generic chage updates.
- Defaults shown in expected prompts imply fixture-controlled prior state before invocation.

