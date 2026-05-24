# Research: sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/gshadow

Source group: `group-005959-1b9c5986195f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/group`

- **Purpose**: Seed `/etc/group` fixture for test `56_gpasswd_add_user_to_group`; defines initial group memberships before `gpasswd` runs.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:member1,member2`.
  - `foo` user is already a member of `bin` (GID 2) and `users` (GID 100).
  - Primary group `foo:x:1000:` exists with no listed supplemental members.
- **Dependencies**:
  - Must align with fixture `/etc/gshadow` and `/etc/passwd` user/group IDs.
  - Parsed by libc/group database readers and shadow `gpasswd` logic.
- **Integration role**:
  - Baseline state for membership mutation checks (add-user behavior, duplicate handling, and file rewrite correctness).
- **Risks**:
  - Any mismatch with `gshadow` can produce ambiguous test outcomes (tool may update one file, reject, or normalize).
  - Pre-existing `foo` memberships may hide idempotency bugs if target group overlaps.
- **Study notes**:
  - This fixture uses many distro-like system groups, but only a few (`foo`, `users`, `bin`) are likely semantically relevant to assertions.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same test; mirrors group records for shadow-aware tooling.
- **Important symbols/config**:
  - Format: `group_name:encrypted_passwd:admins:members`.
  - Memberships mirror `/etc/group` (`bin:*::foo`, `users:*::foo`).
  - Most entries use `*` (no usable group password); `crontab`/`Debian-exim` use `x`.
- **Dependencies**:
  - Must stay in lockstep with `/etc/group` names and membership lists.
  - Used by `gpasswd` for privileged group metadata updates.
- **Integration role**:
  - Enables test coverage of dual-file update behavior (`group` + `gshadow`) when adding a user to a group.
- **Risks**:
  - Divergence from `/etc/group` can cause failures unrelated to add-user logic.
  - Password-marker differences (`*` vs `x`) may trigger branch-specific behavior in parsers/tools.
- **Study notes**:
  - Empty admin fields across entries suggest this case focuses on membership edits, not delegated group administration.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/passwd`

- **Purpose**: User account fixture so `gpasswd` can resolve subject user/group identities during the test.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000:::/bin/false` is the test user.
  - `Debian-exim` and `foo` have non-login shells (`/bin/false`), indicating service/test accounts.
- **Dependencies**:
  - `foo` UID/GID must match `/etc/group` entry `foo:x:1000:`.
  - Consumed together with `/etc/shadow` for full account validity.
- **Integration role**:
  - Provides canonical user existence checks for `gpasswd` add-member operations.
- **Risks**:
  - Missing or mismatched `foo` identity would convert test semantics from “add existing user” to error-path behavior.
- **Study notes**:
  - Supplemental group membership is not stored here; assertions should inspect `group/gshadow` only.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture paired with `/etc/passwd`; ensures account database is structurally complete.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.
  - System users mostly use `*` (non-login/disabled).
- **Dependencies**:
  - Must contain entries for users in `/etc/passwd`, especially `foo`.
  - Parsed by shadow utilities even when test focus is group membership.
- **Integration role**:
  - Stabilizes environment so `gpasswd` tests run without unrelated account-db validation failures.
- **Risks**:
  - If this file is malformed or missing user rows, failures may be attributed incorrectly to group tooling.
- **Study notes**:
  - Password lock state is likely incidental here; group modifications should not require login-capable credentials in this fixture model.

