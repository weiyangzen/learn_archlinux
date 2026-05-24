# Research: sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/config/etc/gshadow

Source group: `group-007515-a7dee4cc0a43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for the `userdel_delete_user_no_shadow_entry` test case; defines primary/supplementary group state before running `userdel`.
- **Important symbols/configuration:**
  - `users:x:100:foo` makes `foo` a supplementary member of `users`.
  - Per-user private groups exist: `foo:x:1000:` and `foo2:x:1001:`.
  - Broad set of standard system groups included to look like a realistic `/etc/group`.
- **Dependencies:** Parsed together with `/etc/passwd`, `/etc/shadow`, and `/etc/gshadow` by shadow-utils test harness and group-management code paths.
- **Integration role:** Supplies the group-side inputs that `userdel` may need to clean (membership and possibly user-private group handling).
- **Risks:** Intentional cross-file inconsistencies (notably vs `gshadow`) can hide whether failures are from `userdel` logic or fixture mismatch if assertions are weak.
- **Study notes:** Focus on how `foo` appears in supplementary membership and on whether group entries for deleted users are expected to be removed or preserved by this specific test.

### `config/etc/gshadow`
- **Purpose:** Shadowed group-password/admin database fixture paired with `/etc/group`.
- **Important symbols/configuration:**
  - Most entries are locked (`*`), with empty admin/member lists.
  - `crontab:x::` and `Debian-exim:x::` use `x` instead of `*`.
  - `foo:*::` and `foo2:*::` present as private-group shadows.
  - `users:*::` has no member list, unlike `/etc/group` (`foo` listed there).
- **Dependencies:** Consumed with `/etc/group`; consistency handling depends on shadow-utils internals.
- **Integration role:** Tests behavior when group-shadow metadata exists but is not fully synchronized with `/etc/group`.
- **Risks:** Divergence from `/etc/group` may trigger warnings or special paths unrelated to the “no shadow entry for user” condition.
- **Study notes:** Track whether test validates `gshadow` updates for deleted users or ignores them; this affects interpretation of pass/fail.

### `config/etc/passwd`
- **Purpose:** Primary account database fixture defining users targeted by the test.
- **Important symbols/configuration:**
  - Target-like accounts: `foo:x:1000:1000:::/bin/false` and `foo2:x:1001:1001:::/bin/false`.
  - System account baseline included for realism.
  - `foo` exists in `/etc/passwd` (key precondition for deletion attempt).
- **Dependencies:** Must be interpreted alongside `/etc/shadow` for authentication metadata and `/etc/group` for memberships.
- **Integration role:** Establishes that `foo` is a valid passwd entry even if corresponding shadow entry is missing.
- **Risks:** Empty gecos/home fields for `foo`/`foo2` are unusual but valid; tools with strict validation could behave differently if not normalized in tests.
- **Study notes:** Compare `foo` vs `/etc/shadow` to confirm this is the intended mismatch under test.

### `config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow database fixture used to trigger the “no shadow entry” condition.
- **Important symbols/configuration:**
  - `foo` is **absent** from `/etc/shadow` while present in `/etc/passwd`.
  - `foo2:!:` exists and is locked.
  - Extra orphan-like entry `foo3:!:` exists without a passwd counterpart.
  - Standard aging fields populated for many system users.
- **Dependencies:** Coupled tightly to `/etc/passwd`; `userdel` behavior depends on passwd/shadow reconciliation rules.
- **Integration role:** Core fault-injection file for this test: deletion of passwd user with missing shadow record.
- **Risks:** Presence of unrelated inconsistency (`foo3` orphan) can confound root-cause analysis if test expects a single anomaly only.
- **Study notes:** This fixture appears designed to verify graceful handling when shadow cleanup cannot find a matching entry; check whether test also asserts no unintended edits to unrelated shadow rows.

