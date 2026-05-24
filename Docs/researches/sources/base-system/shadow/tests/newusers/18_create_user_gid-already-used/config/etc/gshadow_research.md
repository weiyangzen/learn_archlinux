# Research: sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/gshadow

Source group: `group-006667-ab8bc186d622`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/group`
- **Purpose:** Baseline group database fixture for a `newusers` test focused on “GID already used” behavior.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.).
  - Custom group `bar:x:1043:` is the key test datum (pre-existing GID 1043).
- **Dependencies:** Must stay consistent with `gshadow` (same group names) and `passwd` (users’ primary GIDs must resolve here).
- **Integration role:** Provides the pre-test state that should trigger collision/reuse logic when `newusers` handles group assignment.
- **Risks:**
  - Test can become brittle if it implicitly assumes exact numeric IDs/order.
  - Any mismatch with `gshadow` or `passwd` can cause failures unrelated to the intended GID-collision case.
- **Study notes:** Track how `newusers` treats an existing GID (reuse existing group vs reject/create conflict).

### FILE: `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`.
- **Important symbols/config:**
  - Mirrors group names from `/etc/group`.
  - Most entries use `*` (locked/no direct group password), while some use `x` (`crontab`, `Debian-exim`, `bar`), indicating shadowed group password handling.
- **Dependencies:** Must be name-aligned with `/etc/group`; shadow tools may validate both files together.
- **Integration role:** Ensures the test environment models realistic group-security metadata, not just plain group IDs.
- **Risks:**
  - Drift from `/etc/group` may produce integrity errors that mask `newusers` logic under test.
  - Password marker semantics (`*`, `x`) can affect behavior in some tooling paths.
- **Study notes:** For this case, presence and alignment of `bar` is more important than group password content.

### FILE: `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/passwd`
- **Purpose:** Baseline user account database fixture for the test scenario.
- **Important symbols/config:**
  - Existing user `bar:x:1042:1043::/:/bin/false`.
  - `bar`’s **primary GID is 1043**, matching pre-existing group `bar` in `/etc/group`.
- **Dependencies:** Depends on `/etc/group` for GID resolution and `/etc/shadow` for password/aging state.
- **Integration role:** Establishes that GID 1043 is already in active use by a user, strengthening the collision/“already-used” condition.
- **Risks:**
  - UID/GID assumptions may not generalize across environments if tests are reused outside isolated fixtures.
  - Non-login shells (`/bin/false`) and minimal gecos/home fields can hide unrelated account-policy issues.
- **Study notes:** `bar` is the anchor account for this fixture; verify whether test expects additional user creation to share or conflict with GID 1043.

### FILE: `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/shadow`
- **Purpose:** Password/aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config:**
  - `bar:!:...` and `Debian-exim:!:...` indicate locked passwords.
  - Most system accounts use `*` (non-login/disabled password auth pattern).
- **Dependencies:** One-to-one username alignment with `/etc/passwd` is required.
- **Integration role:** Completes a realistic account database set so `newusers` runs against coherent passwd+shadow state.
- **Risks:**
  - Username mismatch with `/etc/passwd` would cause account DB consistency failures unrelated to GID logic.
  - Aging fields are old-style fixed values; if parsing rules change, fixture maintenance may be needed.
- **Study notes:** For this test, shadow content is mostly supportive; key requirement is that `bar` already exists and is locked, not password-usable.

