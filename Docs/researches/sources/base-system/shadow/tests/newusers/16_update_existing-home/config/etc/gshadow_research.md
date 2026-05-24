# Research: sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/gshadow

Source group: `group-006659-4173b18766c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `shadow` `newusers` test case (`16_update_existing-home`), defining existing groups before mutation.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, etc.) with expected low GIDs.
  - `foo:x:65535:foo` is the key edge entry: very high GID and explicit member `foo`.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and with `gshadow` group-name coverage.
- **Integration role**:
  - Input state for `newusers`; helps verify whether existing group/user associations are preserved or updated.
- **Risks**:
  - `foo` at GID `65535` can expose boundary/validation bugs.
  - Drift vs `gshadow` (no `foo` entry there) may be intentional, but can also surface sync-handling behavior.
- **Study notes**:
  - Compare post-test outputs for whether `foo` group metadata is normalized into `gshadow`.

### FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group` for the same test.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` marker format.
  - No `foo` entry despite `foo` existing in `/etc/group`.
- **Dependencies**:
  - Name alignment with `/etc/group` is expected in healthy state; this fixture intentionally appears partially unsynced.
- **Integration role**:
  - Lets the test observe how `newusers` behaves when `/etc/group` and `/etc/gshadow` are not fully aligned.
- **Risks**:
  - Missing `foo` may trigger creation/repair paths or failure paths depending on tool behavior.
- **Study notes**:
  - Check whether test asserts strict synchronization or tolerates/repairs this mismatch.

### FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/passwd`
- **Purpose**: Baseline account database fixture for `newusers` update behavior.
- **Important symbols/config**:
  - `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh` is the focal record:
    - Existing user.
    - UID/GID at `65535` boundary.
    - **Empty home directory field** (between `...Field::/bin/sh`).
- **Dependencies**:
  - UID/GID and username consistency with `/etc/group`, `/etc/shadow`.
  - Shell/home fields may be targets of update logic in this test.
- **Integration role**:
  - Pre-existing user state that `newusers` should update rather than create anew.
- **Risks**:
  - Empty home and high UID/GID are strong edge conditions for parser/update code.
- **Study notes**:
  - Given test name `update_existing-home`, this file likely sets up a home-field mutation assertion.

### FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/shadow`
- **Purpose**: Secure password-aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - System accounts mostly locked (`*`), `Debian-exim` uses `!`.
  - `foo:eKzSSVkXDoVUM:13906:0:99999:7:::` has an actual hash-like value and standard aging fields.
- **Dependencies**:
  - Must include same usernames as `/etc/passwd` (including `foo`) for account consistency.
- **Integration role**:
  - Ensures `newusers` update flow is validated with an existing shadow entry, not just passwd/group state.
- **Risks**:
  - Password field handling differences (`*`, `!`, hash) can reveal account-lock/state regressions.
- **Study notes**:
  - Inspect whether home updates leave password-aging fields untouched for existing users.

