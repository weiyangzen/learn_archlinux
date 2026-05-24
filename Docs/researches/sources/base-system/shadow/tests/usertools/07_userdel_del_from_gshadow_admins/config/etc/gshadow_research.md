# Research: sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/gshadow

Source group: `group-007335-d5f673aab2c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/group`

- **Purpose**
  - Baseline group database for a shadow `usertools` test case targeting `userdel` cleanup behavior.
  - Establishes where user `foo` appears in normal group membership lists.
- **Important symbols / configuration**
  - `users:x:100:foo,root` is the key line: `foo` is a regular member (4th field) of `users`.
  - `foo:x:1000:` defines a private group for `foo`.
- **Dependencies**
  - Must align with `passwd` (`foo` UID/GID 1000), and `gshadow` (`users` entry mirrors membership/admin state).
  - Consumed by shadow tools that parse `/etc/group` during deletion/update.
- **Integration role**
  - Acts as one half of group state (`group` + `gshadow`) to validate that deleting `foo` updates both consistently.
- **Risks**
  - Divergence from `gshadow` could cause false positives/negatives in test outcomes.
  - Shared membership with `root` in `users` checks selective removal logic (remove `foo`, keep others).
- **Study notes**
  - Compare pre/post test artifacts for `users` and `foo` lines to confirm intended mutation scope.

---

### `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/gshadow`

- **Purpose**
  - Secure group database fixture focused on admin/member fields relevant to this test.
- **Important symbols / configuration**
  - `users:*:foo:root` is central:
    - admin field (3rd): `foo`
    - member field (4th): `root`
  - `foo:*::` provides a gshadow entry for group `foo`.
- **Dependencies**
  - Must correspond to `/etc/group` `users:x:100:foo,root` and existing account `foo` in `passwd`.
  - Parsed/rewritten by shadow utilities when user records are deleted.
- **Integration role**
  - Primary target of this scenario: verify `userdel` removes deleted user from **gshadow admins** (not just members).
- **Risks**
  - Admin/member asymmetry here is intentional; implementations that only scrub member lists will fail.
  - Empty-field formatting must be preserved to avoid parser/fixture mismatch.
- **Study notes**
  - Validate that only `foo` is removed from `users` admin field while `root` membership remains intact.

---

### `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/passwd`

- **Purpose**
  - User account fixture providing the deletable principal `foo` and standard system users.
- **Important symbols / configuration**
  - `foo:x:1000:1000:::/bin/false` defines target account.
  - System/service accounts provide realistic background but are not direct test targets.
- **Dependencies**
  - Links to `/etc/shadow` for authentication state and `/etc/group`/`gshadow` for primary/supplementary groups.
- **Integration role**
  - Source of truth for account existence; `userdel foo` should remove this entry and trigger group/gshadow cleanup.
- **Risks**
  - If `foo` entry is missing or inconsistent with group files, test intent collapses.
  - Non-login shell (`/bin/false`) reduces side effects; still, UID/GID consistency is required.
- **Study notes**
  - Track whether test asserts only group metadata cleanup or full account-file mutation set.

---

### `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/shadow`

- **Purpose**
  - Password aging/auth fixture paired with `passwd`, including target user `foo`.
- **Important symbols / configuration**
  - `foo:!:12977:0:99999:7:::` indicates locked password for `foo`.
  - `Debian-exim:!` and many `*` locked/system entries create realistic baseline.
- **Dependencies**
  - One-to-one account mapping with `/etc/passwd`; parsed by shadow suite during account deletion.
- **Integration role**
  - Ensures `foo` is a complete account object across identity/auth files before `userdel`.
- **Risks**
  - Inconsistent presence between `passwd` and `shadow` can change `userdel` code path and confound the gshadow-admin assertion.
- **Study notes**
  - For this test theme, `shadow` is supporting context; the key behavioral assertion remains gshadow admin-field cleanup.

