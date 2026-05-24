# Research: sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/data/mailbox.perms

Source group: `group-008191-ff977ab3b487`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/data/mailbox.perms`
- **Purpose:** Fixture for mailbox metadata in the `usermod -l` mailbox-move test case.
- **Important symbols/config:**
  - `7` (leading numeric field; harness-specific metadata field, likely compared literally).
  - Mode: `-rw-r--r--`
  - Ownership: `bar:mail`
  - Path: ``/var/mail/bar``
- **Dependencies:** Requires a `bar` account, `mail` group, and spool path convention `/var/mail/<login>`.
- **Integration role:** Acts as an expected-state assertion target for mailbox file ownership/location after login rename workflow.
- **Risks:** Parsing is brittle if harness expects exact spacing/quoting/backticks; ownership correctness depends on stable UID/GID name resolution.
- **Study notes:** Confirm how the test harness interprets the first field (`7`) and whether it is inode/link-count/stat-derived vs literal expected token.

### `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/data/passwd`
- **Purpose:** Synthetic `passwd` database used as input state for the test scenario.
- **Important symbols/config:**
  - Standard system accounts plus target user:
    - `bar:x:1000:1000::/home/foo:/bin/false`
  - Mail-related baseline:
    - `mail:x:8:8:mail:/var/mail:/bin/sh`
- **Dependencies:** Consumed by shadow test tooling that substitutes local NSS/user database during test execution.
- **Integration role:** Defines account identity and names used by mailbox path/ownership assertions (`bar`, `mail`), and provides deterministic UID/GID layout.
- **Risks:** Name/GID mismatches (especially `mail` group id/name) can cause ownership assertions to fail; `/home/foo` for user `bar` signals nontrivial rename state and should be preserved exactly.
- **Study notes:** Field format is `name:passwd:uid:gid:gecos:home:shell`; the target line suggests this fixture may represent a post-rename or transitional account state.

### `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/data/shadow`
- **Purpose:** Companion synthetic `shadow` database aligned with the `passwd` fixture.
- **Important symbols/config:**
  - `bar:!:12977:0:99999:7:::` (locked password entry for test user).
  - Most system entries use `*`; `Debian-exim` and `bar` use `!`.
- **Dependencies:** Must stay consistent with usernames in `passwd` (1:1 account-name mapping).
- **Integration role:** Enables test runs that require complete account database files without relying on host shadow data.
- **Risks:** Any username drift from `passwd` breaks account lookup; policy fields are likely not test focus but malformed colon fields would break parser expectations.
- **Study notes:** Emphasis appears to be deterministic account presence, not authentication behavior; lock markers (`!`/`*`) keep accounts non-loginable during tests.

