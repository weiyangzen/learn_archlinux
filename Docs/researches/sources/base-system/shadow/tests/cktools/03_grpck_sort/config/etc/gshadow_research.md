# Research: sources/base-system/shadow/tests/cktools/03_grpck_sort/config/etc/gshadow

Source group: `group-004834-711c1525c16c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/03_grpck_sort/config/etc/group`

- **Purpose**: Test fixture for `grpck` sorting behavior, with many standard system groups plus a custom user/group (`foo`).
- **Important symbols/configuration**:
  - Format: `group_name:password_placeholder:GID:members`.
  - Not sorted by GID or strict lexical order (`kmem` before `sys`, `shadow` before `gnats`), which is likely intentional input for a sort/check tool.
  - `users:x:100:foo` links user `foo` as a supplementary member.
  - `foo:x:1000:` defines a standalone group for the custom account.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Membership/user linkage depends on `passwd` entry for `foo`.
- **Integration role**:
  - Core input to `grpck` test case `03_grpck_sort`; used to verify normalization/reordering and cross-file consistency handling.
- **Risks**:
  - Any mismatch with `gshadow` or missing referenced users can shift failure mode from “sort behavior” to “consistency error,” reducing test specificity.
- **Study notes**:
  - Check whether expected output compares ordering, semantic equivalence, or both.
  - Track how `grpck` treats groups with members vs empty member lists during sort.

---

### `sources/base-system/shadow/tests/cktools/03_grpck_sort/config/etc/gshadow`

- **Purpose**: Companion fixture to `group`, providing secure group metadata for the same set of groups.
- **Important symbols/configuration**:
  - Format: `group_name:password:admins:members`.
  - Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`.
  - Includes `foo:*::` and `users:*::` but does not duplicate `foo` membership text from `group`.
- **Dependencies**:
  - Group name set should match `/etc/group` exactly for `grpck` consistency checks.
- **Integration role**:
  - Enables `grpck` to validate shadow-group alignment while exercising sort logic.
- **Risks**:
  - Divergent ordering or missing groups vs `group` can trigger structural errors that may mask intended sort assertions.
- **Study notes**:
  - Confirm whether this test expects `grpck` to rewrite `gshadow` ordering in lockstep with `group`.

---

### `sources/base-system/shadow/tests/cktools/03_grpck_sort/config/etc/passwd`

- **Purpose**: Account database fixture providing user identities referenced by group fixtures.
- **Important symbols/configuration**:
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Includes standard system accounts and custom `foo:x:1000:1000:::/bin/false`.
  - `foo`’s primary GID (`1000`) matches `group` entry `foo:x:1000:`.
  - `nobody` exists here but no explicit `nogroup` membership list entries are required.
- **Dependencies**:
  - `foo` membership in `group` (`users` group member list) depends on this user existing.
  - Username alignment with `shadow` is required.
- **Integration role**:
  - Provides identity context so group checks can validate member references and account/group relationships.
- **Risks**:
  - UID/GID drift or missing users can cause false negatives unrelated to sort behavior.
- **Study notes**:
  - Verify whether test harness runs only `grpck` or also account consistency checks that read `passwd`/`shadow`.

---

### `sources/base-system/shadow/tests/cktools/03_grpck_sort/config/etc/shadow`

- **Purpose**: Secure password-aging fixture aligned to `passwd` users.
- **Important symbols/configuration**:
  - Format: `user:passwd_hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; most system users use `*`; `Debian-exim` and `foo` use `!` (locked).
  - Entry set mirrors `passwd` usernames, including `foo`.
- **Dependencies**:
  - Must remain username-synchronized with `passwd`; otherwise account validation errors can interfere with group-focused tests.
- **Integration role**:
  - Completes full NSS-style account fixture set used by shadow-utils tests, even when focus is `grpck`.
- **Risks**:
  - Username mismatch or malformed aging fields can fail broader checks before sort logic is exercised.
- **Study notes**:
  - For this case, shadow contents appear mostly incidental; main value is keeping fixture realistic and internally coherent.

