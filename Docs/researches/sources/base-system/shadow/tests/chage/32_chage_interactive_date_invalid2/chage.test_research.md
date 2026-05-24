# Research: sources/base-system/shadow/tests/chage/32_chage_interactive_date_invalid2/chage.test

Source group: `group-004638-5e495aaa9127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/32_chage_interactive_date_invalid2/chage.test`
- **Purpose:** Shell test harness validating `chage` interactive behavior when an invalid date is entered, and asserting system account files remain in expected state.
- **Important symbols/configuration:** `set -e`; shared helpers `. ../../common/config.sh` and `. ../../common/log.sh`; lifecycle calls `save_config`, `change_config`, `restore_config`; failure trap `trap 'log_status "$0" "FAILURE"; restore_config' 0`; executes `./run.exp`; verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.
- **Dependencies:** POSIX shell, `expect` runner script, common Shadow test utilities (`config.sh`, `log.sh`, `compare_file.pl`), and writable test environment for `/etc/*` fixture swapping.
- **Integration role:** Top-level orchestrator for this case in the Shadow test suite; it prepares fixtures, runs the interaction script, and enforces postconditions by file comparison.
- **Risks:** Log start message text (“creates a shadow entry if there were none”) appears mismatched to this invalid-date scenario, which can mislead triage; trap-on-EXIT pattern is robust but easy to break if future edits add early `exit` paths without care.
- **Study notes:** Confirm how `change_config` materializes `myuser1` from local config inputs; inspect expected fixture files under `config/etc/*` to understand the exact invariants being asserted after failure.

## `sources/base-system/shadow/tests/chage/32_chage_interactive_date_invalid2/config.txt`
- **Purpose:** Minimal fixture input declaring one group for test environment setup.
- **Important symbols/configuration:** Single directive: `group foo, GID 1000`.
- **Dependencies:** Parsed by shared config tooling (`change_config` pipeline from `../../common/config.sh`).
- **Integration role:** Seeds deterministic group state so file comparisons in `chage.test` are stable.
- **Risks:** Extremely sparse fixture may rely heavily on defaults from shared tooling; hidden defaults can make behavior less obvious to new contributors.
- **Study notes:** Locate parser rules for `config.txt` format to verify whether user/account entries are implicit or sourced elsewhere for `myuser1`.

## `sources/base-system/shadow/tests/chage/32_chage_interactive_date_invalid2/run.exp`
- **Purpose:** Drives interactive `/usr/bin/chage myuser1` session and confirms invalid date input causes an error and process termination.
- **Important symbols/configuration:** `set timeout 5`; `spawn /usr/bin/chage myuser1`; regex `expect -re` prompts for min/max age and last-change date; sends `13`, `14`, then invalid `2000-mm-42`; expects exact error text `chage: error changing fields\r\n`; final `expect` enforces `eof`.
- **Dependencies:** `expect` interpreter, stable prompt text format from `chage`, local user `myuser1`.
- **Integration role:** Behavioral core of the test; validates command-line UX/error path under malformed date entry during interactive edits.
- **Risks:** Prompt matching is brittle across localization or message wording changes; comment indicates regex escaping limitations around brackets, suggesting fragile maintenance; short timeout (`5s`) can cause flakes on slow CI.
- **Study notes:** If failures appear after upstream prompt/text changes, first relax/anchor regex patterns before assuming functional regression in date validation logic.

