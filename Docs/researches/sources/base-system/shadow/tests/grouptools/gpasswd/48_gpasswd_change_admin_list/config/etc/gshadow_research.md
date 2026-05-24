# Research: sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/gshadow

Source group: `group-005927-0f6b51c1405a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for test case `48_gpasswd_change_admin_list`.
- **Important symbols/config:** `users:x:100:foo` is the key target group/member state; `foo:x:1000:` provides a user-private group; many standard system groups are included to simulate a realistic file.
- **Dependencies:** Must align with `/etc/passwd` (`foo` user exists) and `/etc/gshadow` (`users` membership/admin metadata).
- **Integration role:** `gpasswd` updates group admin/member metadata via `gshadow`, with `group` membership expected to stay coherent for NSS/group parsing.
- **Risks:** Drift between `group` and `gshadow` can make assertions flaky; large fixture increases noise when diffing expected test changes.
- **Study notes:** Track `users` line before/after test; confirm only intended admin-list-related fields change.

### [sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/gshadow)
- **Purpose:** Shadow-group fixture where `gpasswd` admin-list operations are primarily exercised.
- **Important symbols/config:** `users:*:foo:foo` is central:
  - password field `*` (locked/no direct group password),
  - admin list `foo` (3rd field),
  - member list `foo` (4th field).
- **Dependencies:** Corresponds to `users:x:100:foo` in `/etc/group`; depends on `foo` account presence in `/etc/passwd`.
- **Integration role:** Source of truth for group admins; test likely validates edits to 3rd field (admin list) while preserving other fields.
- **Risks:** Admin/member field confusion (3rd vs 4th) is a common regression source; empty vs non-empty list serialization can break exact-match tests.
- **Study notes:** For this case, prioritize diffs on `users` entry field boundaries and delimiter correctness.

### [sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/passwd)
- **Purpose:** User database fixture ensuring referenced principals exist during group-tool execution.
- **Important symbols/config:** `foo:x:1000:1000:::/bin/false` is the test user; standard service/system accounts provide realistic environment.
- **Dependencies:** Supplies identities referenced by `/etc/group` and `/etc/gshadow` (`foo`, `Debian-exim`, etc.).
- **Integration role:** Lets `gpasswd`/libc account lookups resolve users when validating admin/member updates.
- **Risks:** Missing or mismatched usernames/GIDs would invalidate group-admin operations and produce misleading failures.
- **Study notes:** Verify `foo` UID/GID and name consistency across all four fixture files when debugging test breakage.

### [sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/shadow)
- **Purpose:** Password-shadow fixture completing account state for tools that expect full `/etc` auth files.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked passwords; most service accounts use `*`; root has a real hash.
- **Dependencies:** Must match `/etc/passwd` usernames exactly.
- **Integration role:** Usually peripheral for `gpasswd` admin-list logic, but needed for consistent account database behavior in test harness/chroot.
- **Risks:** Real root hash in test data can be sensitive if reused outside isolated fixtures; legacy hash format and old day counters may trigger policy/tooling warnings.
- **Study notes:** Treat as support data; unless auth behavior is under test, focus failure analysis on `group`/`gshadow` first.

