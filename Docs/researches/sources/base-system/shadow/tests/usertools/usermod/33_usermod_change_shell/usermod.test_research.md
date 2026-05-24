# Research: sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/usermod.test

Source group: `group-008142-a5aac72fd1ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config.txt`

- **Purpose:** Declares preconditions for the test environment.
- **Important configuration:**  
  - `user foo exists, UID 1000`  
  - `user foo2 exists, UID 1001`
- **Dependencies:** Consumed by the test harness/provisioning layer (not shown here) to ensure required users exist before running `usermod.test`.
- **Integration role:** Acts as scenario setup metadata for the `33_usermod_change_shell` test case.
- **Risks:** If the harness does not enforce these exact users/UIDs, the test can fail for setup reasons rather than `usermod` behavior.
- **Study notes:** Verify where this file is parsed in the common test framework to confirm whether UID strictness is required or just user presence.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/usermod.test`

- **Purpose:** End-to-end regression test that verifies `usermod -s` can change a user’s login shell.
- **Important symbols/flow:**
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test helpers.
  - `save_config` / `restore_config` / `change_config`: lifecycle around system file mutation.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on exit.
  - Core action: `usermod -s /bin/bash foo`.
  - Assertions: `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.
- **Dependencies:** POSIX shell, `usermod`, shared scripts in `tests/common`, Perl comparator script, and fixture files under `data/` and `config/etc/`.
- **Integration role:** Part of shadow’s `usertools/usermod` test suite; validates shell-change behavior plus no unintended changes to group/shadow databases.
- **Risks:**
  - Touches `/etc/*`; requires isolated test environment and appropriate privileges.
  - Hardcoded shell path (`/bin/bash`) and username (`foo`) may reduce portability if setup diverges.
  - Correctness relies heavily on fixture accuracy.
- **Study notes:** Check expected fixture diffs (especially `data/passwd`) to confirm exactly which passwd fields are intended to change and that group/shadow/gshadow are intentionally invariant.

