# Research: sources/base-system/shadow/tests/grouptools/gpasswd/32_gpasswd_add_user_to_group-no_shadow_group/config/etc/gshadow

Source group: `group-005863-73329489d466`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose:** Baseline public group database fixture for `gpasswd` test case `32_gpasswd_add_user_to_group-no_shadow_group`.
- **Important symbols/config:**
  - Format: `group:passwd_placeholder:gid:members`.
  - `users:x:100:foo` is the likely mutation target (already has one member).
  - `foo:x:1000:` defines primary group for user `foo` (GID 1000).
- **Dependencies:** Must stay coherent with `config/etc/gshadow` (secure group metadata) and `config/etc/passwd` (usernames and primary GIDs).
- **Integration role:** Input state consumed by shadow suite tools (`gpasswd`, possibly `grpck`) during test execution.
- **Risks/edge cases:**
  - At least one group appears here without matching `gshadow` entry (`bin`), matching the test’s “no_shadow_group” scenario.
  - Membership drift between `group` and `gshadow` can cause tool warnings or auto-repair behavior.
- **Study notes:** Verify which exact group is intentionally missing in `gshadow` and whether expected behavior is “create shadow-group entry” vs “operate without it”.

### FILE: `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group` for the same `gpasswd` test.
- **Important symbols/config:**
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (non-usable group password); some use `x` (`crontab`, `Debian-exim`) to represent alternate password handling.
  - `users:*::foo` mirrors `/etc/group` member list for `users`.
- **Dependencies:** Must map by group name to `/etc/group`; membership/admin fields should remain logically synchronized.
- **Integration role:** `gpasswd` reads/writes this file for member/admin updates and for handling groups with/without shadow entries.
- **Risks/edge cases:**
  - Missing entry corresponding to a `/etc/group` group is the core failure-mode under test.
  - Inconsistent member lists (`group` vs `gshadow`) can make assertions flaky if tools normalize one file.
- **Study notes:** After operation, check whether tool backfills missing group shadow record and how it seeds passwd/admin/member fields.

### FILE: `config/etc/passwd`
- **Purpose:** User account fixture defining valid usernames, UIDs, primary GIDs, homes, and shells for group-tool tests.
- **Important symbols/config:**
  - `foo:x:1000:1000:::/bin/false` is the test user anchor.
  - Service/system users are present to simulate realistic account tables.
  - `x` in password field indicates shadow-backed auth data.
- **Dependencies:** Username/GID references must align with `/etc/group` and `/etc/shadow`.
- **Integration role:** Provides identity existence checks for `gpasswd` add-member operations.
- **Risks/edge cases:**
  - If target user is absent here, `gpasswd` should fail before group mutation.
  - Non-login shells (`/bin/false`) are irrelevant to membership but useful to ensure auth/login behavior does not interfere with test intent.
- **Study notes:** Confirm test actor/target user names match this fixture exactly; many failures are simple name mismatches.

### FILE: `config/etc/shadow`
- **Purpose:** Secure password/aging fixture backing `/etc/passwd` users.
- **Important symbols/config:**
  - Format includes hash/lock marker plus aging fields.
  - `root` has an actual hash; most system users are `*`; `foo` is locked (`!`).
- **Dependencies:** One-to-one username alignment with `/etc/passwd`.
- **Integration role:** Mostly background realism for full account stack; not primary mutation target for `gpasswd` group-add tests.
- **Risks/edge cases:**
  - Locked users (`!`) should not block non-authenticated fixture-level membership edits in this test context.
  - Aging/hash values are legacy-style test data; avoid inferring runtime auth semantics beyond account lock state.
- **Study notes:** Treat this as supporting consistency data; if tests fail here, it usually signals fixture integrity issues, not group-tool logic directly.

