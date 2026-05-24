# Research: sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/data/gshadow

Source group: `group-005765-a68764bc5d4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/data/group`

**Purpose**
Fixture for a `gpasswd` test case focused on changing a group member list. It models an `/etc/group`-style baseline before mutation.

**Important symbols / configuration**
- Format: `group_name:x:GID:member1,member2,...`
- Key test-relevant entries:
  - `users:x:100:foo` (explicit initial member list containing `foo`)
  - `foo:x:1000:` (group named `foo`, no listed members)
- Broad set of standard system groups provides realistic noise/context (root, daemon, sudo, etc.).

**Dependencies**
- Consumed by shadow `grouptools/gpasswd` test harness.
- Semantically paired with sibling `gshadow` fixture; both must stay aligned on group names and membership expectations.

**Integration role**
- Acts as the authoritative visible group membership source for the scenario.
- Lets the test verify whether `gpasswd` correctly rewrites member lists (likely add/remove/replace behavior) in a realistic file.

**Risks / edge considerations**
- Membership coherence risk if `group` and `gshadow` diverge after test operations.
- Presence of both a user/member name `foo` and a group named `foo` can expose name-resolution assumptions in tooling.
- Large baseline can hide unintended edits if assertions are too broad.

**Study notes**
- In this fixture, only `users` has an explicit member (`foo`); that is likely the primary mutation target.
- The `x` password field indicates shadowed group password handling, pushing sensitive state to `gshadow`.

---

## `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/data/gshadow`

**Purpose**
Companion `/etc/gshadow` fixture for the same `gpasswd` member-list test, representing protected group metadata.

**Important symbols / configuration**
- Format: `group_name:password:admins:members`
- Most groups use `*` in password field (locked/no valid group password).
- Notable exceptions:
  - `crontab:x::`
  - `Debian-exim:x::`
- `users:*::foo` mirrors the `group` fixture member list for `users`.

**Dependencies**
- Must stay structurally and semantically synchronized with `data/group`.
- Parsed/updated by `gpasswd` logic under test and validated by test expectations.

**Integration role**
- Provides the shadow-side membership/admin state that `gpasswd` is expected to update consistently with `/etc/group`.
- Enables detection of partial updates (e.g., only one file changed).

**Risks / edge considerations**
- Any mismatch with `group` (especially for `users`) can produce false failures or mask real regressions.
- Mixed password markers (`*` vs `x`) may trigger different code paths; good for coverage, but brittle if assertions assume uniform markers.
- Empty admin fields across entries mean admin-handling behavior is not deeply exercised in this specific fixture.

**Study notes**
- The key invariant appears to be `users` membership parity between `group` and `gshadow`.
- This fixture is minimal on special admin/member complexity, suggesting this case targets member-list rewrite mechanics rather than admin/password management.

