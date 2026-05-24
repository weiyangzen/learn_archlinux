# Research: sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005795-b623705b4596`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**  
Baseline group database for `gpasswd` test case `13_gpasswd_change_member_list-no_gshadow_file`, defining group IDs and explicit member lists.

**Important symbols/configuration**  
- `users:x:100:foo` is the key test datum: group `users` includes member `foo`.
- `foo:x:1000:` defines a dedicated group for user `foo` (GID 1000).
- Standard system groups are present to keep the environment realistic and avoid edge effects from a minimal file.
- Password field is uniformly `x`, indicating shadowed group passwords (normally in `/etc/gshadow`).

**Dependencies**  
- Coupled with `passwd` via usernames (`foo`, system users) and primary GIDs.
- Coupled with `gshadow` for secure group metadata and member/admin parity.

**Integration role**  
- Acts as one of the authoritative inputs that `gpasswd` modifies when changing group membership.
- In this scenario, likely the file that must remain authoritative if `gshadow` is missing during execution.

**Risks**  
- Divergence risk if `group` and `gshadow` member lists are not kept in sync.
- Duplicate or inconsistent GID/name mappings would invalidate test assumptions (none visible here).

**Study notes**  
- Focus on transitions of `users` membership before/after test execution.
- Verify whether writes occur only to `group` when `gshadow` is absent.

---

### `config/etc/gshadow`
**Purpose**  
Shadow group metadata baseline, mirroring group names and storing secure admin/member fields.

**Important symbols/configuration**  
- Format is `group:passwd:admins:members`.
- `users:*::foo` mirrors `/etc/group` membership for `users`.
- Most entries use `*` (locked/disabled group password).
- `crontab:x::` and `Debian-exim:x::` use `x`, differing from `*`, which may reflect fixture realism.

**Dependencies**  
- Must align with `/etc/group` entries by group name and intended membership semantics.
- Used by `gpasswd` when present; path name implies this test examines behavior when it is not available at runtime.

**Integration role**  
- Provides the “normal” synchronized shadow state in fixture config.
- Serves as comparison baseline for member-list consistency logic.

**Risks**  
- If this file is removed/ignored in test flow, stale assumptions about synchronization can mask bugs.
- Mixed password markers (`*` vs `x`) could affect code paths if password-field handling is under test.

**Study notes**  
- Confirm test harness step that enforces “no gshadow file” condition.
- Track whether `gpasswd` reconstructs or bypasses `gshadow` logic.

---

### `config/etc/passwd`
**Purpose**  
User account database baseline required for name resolution and UID/GID mapping in group-management tests.

**Important symbols/configuration**  
- `foo:x:1000:1000:::/bin/false` is the key non-system user.
- System/service users align with many group entries.
- Shells like `/bin/false` reduce interactive-login side effects in test fixtures.

**Dependencies**  
- References group IDs defined in `/etc/group`.
- Consumed by NSS/account lookup during `gpasswd` operations.

**Integration role**  
- Ensures target member `foo` exists as a valid account when group membership is edited.
- Prevents false negatives from “unknown user” errors.

**Risks**  
- UID/GID mismatch between `passwd` and `group` could alter behavior unrelated to target logic.
- Missing user entries would conflate membership-change logic with account-validation failures.

**Study notes**  
- Validate that `foo` remains resolvable throughout test setup and execution.
- Keep attention on whether test mutates only group membership, not account data.

---

### `config/etc/shadow`
**Purpose**  
Shadow password baseline for user authentication metadata; mostly fixture completeness for a realistic `/etc` set.

**Important symbols/configuration**  
- `foo:!:` and `Debian-exim:!:` indicate locked passwords.
- Most system accounts use `*`, also non-loginable.
- Includes standard aging fields (`lastchg:min:max:warn...`), not central to group membership edits.

**Dependencies**  
- Tied to `/etc/passwd` usernames.
- Generally orthogonal to `gpasswd` group-member manipulation.

**Integration role**  
- Supports coherent account database state in the test root.
- Reduces unrelated failures from incomplete auth files.

**Risks**  
- Low direct risk to this test’s target behavior.
- Inconsistent username coverage with `passwd` would destabilize fixture validity.

**Study notes**  
- Treat as supporting fixture data, not primary assertion surface.
- Prioritize diffing `group` (and possibly `gshadow`) for this case’s behavioral checks.

