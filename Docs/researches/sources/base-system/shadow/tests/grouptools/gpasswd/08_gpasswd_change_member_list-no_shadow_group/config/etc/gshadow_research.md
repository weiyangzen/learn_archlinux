# Research: sources/base-system/shadow/tests/grouptools/gpasswd/08_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow

Source group: `group-005775-9775eb73a05d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database for the test fixture `08_gpasswd_change_member_list-no_shadow_group`; it defines the membership state that `gpasswd` will edit.
- **Important symbols/config**:
  - `users:*:100:foo,bin` is the key line: group `users` has GID `100`, password placeholder `*`, and explicit members `foo,bin`.
  - `foo:x:1000:` defines a separate group owned by user `foo` (common per-user private group pattern).
- **Dependencies**:
  - Member names in `users` depend on valid accounts in `passwd` (`foo` and `bin` exist there).
  - Normally paired with `gshadow`; here, `users` exists in `group` but is missing in `gshadow`.
- **Integration role**: This is the authoritative membership input for the “no shadow group entry” edge case in `gpasswd` member-list updates.
- **Risks**:
  - `group`/`gshadow` divergence can cause inconsistent behavior across tools.
  - Name-based membership (`foo,bin`) can become stale if users are renamed/removed.
- **Study notes**: Focus on whether `gpasswd` updates this line correctly and whether it also repairs/creates the corresponding `gshadow` entry.

### `config/etc/gshadow`
- **Purpose**: Shadowed group security file paired with `group`; used to store group admins/passwords and optional member list securely.
- **Important symbols/config**:
  - Most entries are `name:*::` (locked group password, no admins/members listed).
  - `crontab:x::` and `Debian-exim:x::` are exceptions with `x` marker style.
  - **No `users` entry exists**, which is the core negative condition for this test.
- **Dependencies**:
  - Should mirror group names from `group`; mismatch is intentional here.
  - Consumed by group-management tools (`gpasswd`) when writing secure group metadata.
- **Integration role**: Provides the missing-shadow-entry condition that validates fallback/repair logic when changing group members.
- **Risks**:
  - Missing entry can trigger failures or partial updates if tool logic is brittle.
  - Inconsistent password marker conventions (`*` vs `x`) may expose parser/compatibility edge cases.
- **Study notes**: Verify whether `gpasswd` creates `users` in `gshadow`, preserves file format, and avoids corrupting unrelated entries.

### `config/etc/passwd`
- **Purpose**: Account database backing username resolution for group membership operations.
- **Important symbols/config**:
  - `bin:x:2:2:...` and `foo:x:1000:1000:...` are the users referenced by `group` membership.
  - Shells like `/bin/false` for `foo` and `Debian-exim` indicate non-login/system-style test accounts.
- **Dependencies**:
  - Usernames must align with member lists in `group`/`gshadow`.
  - Primary GIDs map to entries in `group` (e.g., `foo` primary GID `1000` -> group `foo`).
- **Integration role**: Ensures membership edits in `group` target real principals, not dangling names.
- **Risks**:
  - If referenced users were absent, behavior would test a different path (invalid member handling).
  - Legacy/system accounts broaden fixture realism but can distract from the single target case.
- **Study notes**: Confirm test assertions are about `users` membership handling, not user existence validation.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication shadow file for accounts; included for complete NSS/auth fixture consistency.
- **Important symbols/config**:
  - `root` has a hash; many system users use `*` (locked).
  - `Debian-exim` and `foo` use `!` (disabled password login).
- **Dependencies**:
  - Username set must match `passwd`.
  - Not directly used for group membership edits but often required in full account-management test environments.
- **Integration role**: Stabilizes environment so `gpasswd` tests run with realistic `/etc` layout and no missing-account-side effects.
- **Risks**:
  - Realistic hash data in fixtures can be sensitive in other contexts (less an issue in test-only repo data).
  - Divergence from `passwd` would create unrelated failures.
- **Study notes**: Treat as supporting fixture; unless the test explicitly touches auth/account locking, changes here should be unnecessary for `gpasswd` member-list behavior.

