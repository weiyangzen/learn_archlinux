# Research: sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/gshadow

Source group: `group-007535-52c1d3ef1d81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/group`
- **Purpose**: Fixture for `/etc/group` in shadow’s `userdel` test case (`57_userdel_locked_group`), defining Unix groups and supplemental memberships before deletion.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:GID:member_list`.
  - `foo` appears as member of multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`), plus its own primary group `foo:x:1000:`.
  - Mixed system GIDs and regular-user GIDs (`100`, `101`, `102`, `1000`).
- **Dependencies**:
  - Must align with `/etc/passwd` primary GID mapping (`foo` has GID `1000` there).
  - Should be synchronized with `/etc/gshadow` member/admin lists.
- **Integration role**:
  - Provides baseline group membership state that `userdel` is expected to rewrite (remove `foo` from memberships, possibly preserve/delete private group depending test logic/options).
- **Risks**:
  - Membership divergence from `gshadow` can trigger edge behavior.
  - If test assertions assume strict group/gshadow parity, any intentional mismatch can look like a regression.
- **Study notes**:
  - Track every occurrence of `foo` in member lists pre/post `userdel`.
  - Verify whether group `foo` is expected to persist in this specific test.

### `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/gshadow`
- **Purpose**: Fixture for `/etc/gshadow`, adding secure-group metadata (group passwords, admins, members) for the same scenario.
- **Important symbols/config**:
  - Format: `group_name:group_password:admin_list:member_list`.
  - Most groups use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`.
  - `foo` appears in admin/member positions for some groups (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`) and as member/admin in others (`adm`, `tty`, `floppy`).
- **Dependencies**:
  - Coupled with `/etc/group`; `userdel`/group tools often need coherent updates across both files.
  - Parsed by shadow utilities that handle locked group passwords and admin/member cleanup.
- **Integration role**:
  - Exercises `userdel` behavior when user is referenced in gshadow entries under locked group-password conditions.
- **Risks**:
  - Visible inconsistencies vs `/etc/group` (e.g., `tty`/`users`) are likely intentional but can complicate debugging.
  - Incorrect cleanup could leave dangling admin/member references after user deletion.
- **Study notes**:
  - Validate both admin and member fields are scrubbed for `foo`, not just member field.
  - Check how test treats groups with `*` vs `x` password markers.

### `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/passwd`
- **Purpose**: Fixture for account identity/core metadata used by `userdel`.
- **Important symbols/config**:
  - Format: `login:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - Target account: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Mostly system/service accounts with low UIDs and non-login shells.
- **Dependencies**:
  - `foo` references primary group GID `1000`, which must exist in `/etc/group`.
  - Must correspond to `/etc/shadow` entry for same login.
- **Integration role**:
  - Provides the user record `userdel` removes; drives cross-file updates (passwd/shadow/group/gshadow).
- **Risks**:
  - If UID/GID or username mismatches other fixtures, deletion flow may fail before group-cleanup logic is reached.
- **Study notes**:
  - Focus on whether test expects only account removal or also home/group cleanup flags.

### `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config/etc/shadow`
- **Purpose**: Fixture for password-aging and lock state, paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `login:passwd_hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:` indicates locked password (account not password-login capable).
  - Most system accounts use `*`; `root` has actual hash.
- **Dependencies**:
  - One-to-one login mapping with `/etc/passwd`.
  - `userdel` should remove `foo` from both passwd and shadow atomically in test expectations.
- **Integration role**:
  - Ensures deletion path handles locked users (`!`) correctly, not only active-password accounts.
- **Risks**:
  - If lock markers are interpreted differently across platforms/build options, behavior may vary.
- **Study notes**:
  - Distinguish account lock semantics (`!`, `*`) from existence semantics; deletion should be unaffected by login lock state.

