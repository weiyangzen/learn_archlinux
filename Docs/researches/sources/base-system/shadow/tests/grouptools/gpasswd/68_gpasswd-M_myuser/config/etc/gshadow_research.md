# Research: sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/config/etc/gshadow

Source group: `group-005999-6b9f753c5d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for test case `68_gpasswd-M_myuser`; defines group names, GIDs, and supplementary member lists before `gpasswd -M`.
- **Important symbols/config:**
  - `foo:x:1000:` is the focal test group (empty member list initially).
  - Standard system groups are present to emulate a realistic Debian-like base image.
  - Group file format used: `group_name:password_placeholder:GID:member1,member2`.
- **Dependencies:** Must stay consistent with `/etc/gshadow` (same group names) and `/etc/passwd` (users/groups referenced by UID/GID).
- **Integration role:** Input state for grouptools test harness; expected mutation target is likely `foo` member list after command execution.
- **Risks:** If `gpasswd -M` semantics are misunderstood, tests may confuse **primary group membership** (from `/etc/passwd`) with **supplementary membership** (from `/etc/group` member column).
- **Study notes:** `myuser` is not listed here even though its primary GID is 1000 in `passwd`; that distinction is central to this test type.

### `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/config/etc/gshadow`
- **Purpose:** Secure-group metadata fixture paired with `/etc/group` for the same test case.
- **Important symbols/config:**
  - `foo:*::` mirrors `foo` in `/etc/group`, with no admins and no members initially.
  - Most entries use `*` (no valid group password); `crontab`/`Debian-exim` use `x`.
  - Format: `group_name:encrypted_password:admins:members`.
- **Dependencies:** Must be synchronized with `/etc/group` for names and membership changes; `gpasswd` typically updates both files.
- **Integration role:** Verifies that `gpasswd -M` updates shadow-group members consistently, not only plain group file.
- **Risks:** Divergence between `/etc/group` and `/etc/gshadow` can cause false failures or mask real tool bugs.
- **Study notes:** Empty member/admin fields are deliberate baseline to observe exact post-command writes.

### `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/config/etc/passwd`
- **Purpose:** User database fixture providing identities referenced by group operations.
- **Important symbols/config:**
  - `foo:x:1000:1000:::/bin/false` user exists (same numeric ID as `foo` group).
  - `myuser:x:1001:1000:::/bin/bash` is the actor/target user; primary GID is `1000` (`foo` group).
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
- **Dependencies:** Coupled to `/etc/group` GIDs and test harness name lookups.
- **Integration role:** Supplies `myuser` as valid account for `gpasswd -M myuser foo` style behavior.
- **Risks:** Primary-group linkage may lead to ambiguous expectations if test asserts supplementary list updates without considering existing implicit membership via GID.
- **Study notes:** Presence of both `foo` user and `foo` group tests name/ID handling edge cases (same label used for user and group).

### `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`; mostly non-login/system accounts.
- **Important symbols/config:**
  - `myuser::12977:0:99999:7:::` has empty password field.
  - `foo:!:...` and many service accounts with `*`/`!` indicate disabled login/password.
  - Root has a fixed hashed password entry.
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- **Dependencies:** Name alignment with `/etc/passwd` is required for account validity during tests.
- **Integration role:** Not the direct mutation target of `gpasswd`, but required environment completeness for user/group tool behavior.
- **Risks:** Static root hash and legacy-looking hash scheme are acceptable in test fixtures but should never be reused outside isolated tests.
- **Study notes:** This file mainly ensures user records are fully resolvable; group-membership assertions should still focus on `/etc/group` and `/etc/gshadow`.

