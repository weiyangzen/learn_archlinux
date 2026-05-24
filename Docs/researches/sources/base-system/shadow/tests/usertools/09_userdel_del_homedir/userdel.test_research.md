# Research: sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/userdel.test

Source group: `group-007342-aa2dda9ed875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config.txt`

- **Purpose:** Declares precondition data for the test fixture: `user foo exists`.
- **Important symbols/configuration:** Single line requirement; likely consumed by shared test setup tooling to provision `/etc/{passwd,group,shadow,gshadow}` state before running `userdel.test`.
- **Dependencies:** Depends on the surrounding Shadow test harness that interprets `config.txt` files.
- **Integration role:** Minimal scenario definition for test case `09_userdel_del_homedir`; keeps behavioral setup separate from execution script.
- **Risks:** If harness parsing rules change or this precondition is ignored, `userdel -r foo` test becomes invalid (false failures due to missing user).
- **Study notes:** This file encodes test intent at a high level; useful entry point for understanding how user fixtures are declaratively specified in this test suite.

## FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/userdel.test`

- **Purpose:** Verifies that `userdel -r foo` removes user account records and deletes both home directory and mail spool.
- **Important symbols/configuration:**
  - `set -e` for fail-fast behavior.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - `save_config` / `restore_config` for system file rollback.
  - Multiple `trap ... 0` assignments to ensure cleanup and failure logging.
  - Expected-state checks via `../../common/compare_file.pl data/{passwd,group,shadow,gshadow}`.
- **Dependencies:**
  - Shell utilities: `mkdir`, `echo`, `touch`, `chown`, `test`.
  - System paths: `/home/foo`, `/var/mail/foo`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Shadow tool under test: `userdel`.
  - Common harness scripts and Perl comparator.
- **Integration role:** End-to-end behavioral regression test within Shadow’s `usertools` suite; validates side effects across account DB files and filesystem/mail artifacts.
- **Risks:**
  - Writes to real system-like paths (`/home`, `/var/mail`, `/etc`), so isolation is critical.
  - Reassigning `trap` multiple times can accidentally drop earlier cleanup intents if later trap text is edited incorrectly.
  - Requires user/group `foo` ownership operations; environment permission mismatches can cause non-product failures.
- **Study notes:**
  - Test pattern is: prepare fixture -> execute command -> compare canonical expected files -> assert artifact deletion.
  - The script explicitly checks both metadata removal (account files) and data removal (home/mail), clarifying what `-r` is expected to guarantee in this suite.

