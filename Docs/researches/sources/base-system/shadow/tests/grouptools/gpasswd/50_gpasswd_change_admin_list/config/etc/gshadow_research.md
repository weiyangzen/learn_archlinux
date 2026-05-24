# Research: sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/gshadow

Source group: `group-005935-5055622b6f5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/group`

**Purpose**
- Test fixture for `/etc/group` used by the `gpasswd` test case `50_gpasswd_change_admin_list`.
- Provides baseline group membership state before admin-list mutation operations.

**Important symbols / configuration**
- Standard group entries follow `name:passwd:GID:members`.
- `users:x:100:foo` is the key mutable target-like pattern: explicit member list containing `foo`.
- `foo:x:1000:` defines a dedicated group for user `foo`.
- Mix of system groups (low GIDs) and regular groups (e.g., `foo`, `users`).

**Dependencies**
- Must stay consistent with:
  - `config/etc/gshadow` (admin/member shadow metadata per group),
  - `config/etc/passwd` (user existence, primary GIDs).
- Parsed by shadow-utils test harness and `gpasswd` tooling behavior.

**Integration role**
- Serves as authoritative visible group DB input; `gpasswd` changes should reflect here (or be validated against expected results elsewhere in test).

**Risks**
- UID/GID and membership mismatches against `passwd`/`gshadow` can create false negatives.
- Presence of many distro-style groups may hide test intent if assertions are too broad.

**Study notes**
- Focus review on `users` and `foo` lines for admin/member list transitions.
- Validate field semantics separately from password-policy behavior (handled in `gshadow`).

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/gshadow`

**Purpose**
- Shadow-group fixture for the same `gpasswd` admin-list test.
- Stores secure group metadata not present in `/etc/group`.

**Important symbols / configuration**
- Format: `group:passwd:admins:members`.
- `users:*::foo` is central: empty admin list, member `foo`.
- Most groups use `*` (locked/no valid group password); `crontab` and `Debian-exim` use `x`.
- `foo:*::` has no admins/members listed in gshadow.

**Dependencies**
- Must align one-to-one with group names in `/etc/group`.
- Usernames in admin/member fields must exist in `/etc/passwd` (e.g., `foo`).

**Integration role**
- Primary source for `gpasswd` admin-list operations; expected mutations likely occur in third field (`admins`).

**Risks**
- Divergence from `/etc/group` member lists can make tool behavior ambiguous across implementations.
- Special passwd markers (`*`, `x`) may affect tests if password handling is unintentionally exercised.

**Study notes**
- Track before/after admin field changes on target group(s), especially transitions from empty admin list.
- Confirm whether test expects synchronization of member fields across group/gshadow or admin-only edits.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/passwd`

**Purpose**
- User account fixture backing group/admin tests.
- Ensures referenced identities exist for `gpasswd` operations.

**Important symbols / configuration**
- Format: `user:passwd:UID:GID:gecos:home:shell`.
- `foo:x:1000:1000:::/bin/false` is the primary non-system test user.
- System/service accounts included for realistic namespace coverage.

**Dependencies**
- `foo` must match references in `/etc/group` (`users` member) and `/etc/gshadow`.
- Primary GID mapping (`foo` -> 1000) should correspond to `foo` group in `/etc/group`.

**Integration role**
- Supplies identity validation context for group admin/member edits.
- Prevents failures from nonexistent principals during test execution.

**Risks**
- If any referenced user is removed/renamed, `gpasswd` may fail for wrong reason.
- Non-login shells (`/bin/false`) are fine here, but could interfere only if tests accidentally invoke login-dependent flows.

**Study notes**
- For this scenario, only username existence and UID/GID coherence matter; password/auth fields are secondary.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/shadow`

**Purpose**
- Shadow password fixture paired with `/etc/passwd`.
- Completes minimal account DB set expected by shadow-utils in test environments.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Most system accounts are locked (`*`); `Debian-exim` and `foo` use `!` (disabled password).
- `root` has an actual hash entry; others mostly non-authenticating.

**Dependencies**
- Entry names must match `/etc/passwd`.
- Consumed indirectly by account-management utilities in the same toolchain.

**Integration role**
- Not the primary mutation target for `gpasswd` admin-list tests, but required for coherent NSS/shadow state in isolated test configs.

**Risks**
- Inconsistent passwd/shadow user sets can break command execution paths before group logic is reached.
- Realistic root hash in fixtures is unnecessary for this test and may be sensitive in other contexts (though common in legacy fixtures).

**Study notes**
- Treat as supporting fixture integrity: ensure completeness and name alignment, not password-policy semantics.

