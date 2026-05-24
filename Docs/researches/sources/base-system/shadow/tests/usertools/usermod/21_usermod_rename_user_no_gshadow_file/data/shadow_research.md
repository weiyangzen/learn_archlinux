# Research: sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/data/shadow

Source group: `group-008097-a74188f8b743`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/data/group`

- **Purpose**
  - Test fixture for `/etc/group` in a `usermod` rename scenario where `gshadow` is absent.
  - Establishes supplementary group memberships that should be rewritten from old login name to new login name.

- **Important symbols/configuration**
  - User-facing principal is effectively `foo2` (seen as member in multiple groups).
  - Membership occurrences of `foo2` appear in: `adm`, `lp`, `fax`, `floppy`, `users`.
  - Primary group entry exists as `foo:x:1000:` (group name differs from user name `foo2`, but GID matches user’s primary GID in `passwd`).

- **Dependencies**
  - Must be read together with `passwd` for username↔UID/GID mapping.
  - Behavior depends on usermod’s group-file rewrite logic when `gshadow` is missing.

- **Integration role in test**
  - Validates that rename updates all supplementary memberships in `group` without relying on `gshadow`.
  - Also stresses split identity case: login `foo2` with primary group name `foo`.

- **Risks / edge cases**
  - Missing `gshadow` can expose code paths that skip group sync or fail partial updates.
  - Name/GID mismatch (`foo2` user vs `foo` group) can hide bugs if code assumes same-name primary group.

- **Study notes**
  - Track exact pre/post diff for every `foo2` token in member lists.
  - Confirm no unrelated group memberships are modified.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/data/passwd`

- **Purpose**
  - Fixture `/etc/passwd` baseline before rename operation.

- **Important symbols/configuration**
  - Target account: `foo2:x:1000:1000::/home/foo:/bin/false`.
  - Username is `foo2`; UID/GID both `1000`; home path `/home/foo` (does not match username).
  - System accounts provide realistic background noise for parser/rewrite stability.

- **Dependencies**
  - Coupled with `shadow` by login name (`foo2`) and with `group` by GID (`1000`) and supplementary membership name references.

- **Integration role in test**
  - Source of truth for account rename target in usermod.
  - Used to verify rename affects login field while preserving UID/GID and other attributes unless explicitly changed.

- **Risks / edge cases**
  - Non-matching home directory (`/home/foo`) may reveal assumptions that rename implies homedir rename.
  - Locked shell/account settings (`/bin/false`) ensure test does not depend on login-capable user.

- **Study notes**
  - Check whether expected test outcome renames only username token or also home/gecos fields.
  - Validate continuity of UID/GID linkage after rename.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/data/shadow`

- **Purpose**
  - Fixture `/etc/shadow` entries aligned with `passwd`, again for rename behavior without `gshadow`.

- **Important symbols/configuration**
  - Target shadow entry: `foo2:!:12977:0:99999:7:::` (locked password, standard aging values).
  - Most service/system accounts use `*`; some use `!`, representing disabled/locked auth states.

- **Dependencies**
  - Name-keyed with `passwd`; rename must update shadow login key from old to new name.
  - Independent from `gshadow`, which is intentionally absent in this test scenario.

- **Integration role in test**
  - Confirms usermod rename correctly updates `/etc/shadow` record for the account while preserving aging/security fields.
  - Ensures absence of `gshadow` does not block or corrupt shadow rename flow.

- **Risks / edge cases**
  - Partial rename risk: `passwd` updated but `shadow` stale (or vice versa), causing account inconsistency.
  - Lock marker (`!`) must be preserved exactly; rewrite logic must not alter password field semantics.

- **Study notes**
  - Verify atomicity expectations across `passwd`, `group`, `shadow` in this test harness.
  - Compare resulting shadow line field-by-field, not just username token.

