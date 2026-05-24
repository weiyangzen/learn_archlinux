# Research: sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user/gshadow

Source group: `group-007286-21c105d4c7ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user/group`

- **Purpose**: Fixture data for `/etc/group` in a `usermod` rename-user test case.
- **Important symbols/config**:
  - Standard `group` format: `name:password:GID:members`.
  - Contains `test1:x:1000:` (user-private-style group name `test1`, GID 1000, no explicit members).
- **Dependencies**:
  - Must align with `passwd` primary GID references and `gshadow` group names.
- **Integration role**:
  - Provides group-side state when validating effects of renaming a login from `test1` to `test2`.
- **Risks/consistency concerns**:
  - `group` still has `test1`, while `passwd` uses user `test2` with GID 1000; this is valid if group rename is intentionally not performed, but can look inconsistent.
- **Study notes**:
  - Useful for checking whether test expects username rename only, not group-name rename.

---

### FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user/gshadow`

- **Purpose**: Companion fixture for `/etc/gshadow` (secure group metadata) for the same rename test.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most entries use `*` (no usable group password), some use `x`.
  - Contains `test1:!::` (locked group password field for group `test1`).
- **Dependencies**:
  - Group names must mirror `/etc/group`; here both include `test1`.
- **Integration role**:
  - Ensures group-security metadata remains synchronized with `group` during/after rename behavior checks.
- **Risks/consistency concerns**:
  - If tool renames group but not gshadow (or vice versa), files diverge and validation tools would fail.
- **Study notes**:
  - Presence of unchanged `test1` reinforces that this scenario likely isolates login rename from group rename.

---

### FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user/passwd`

- **Purpose**: Fixture for `/etc/passwd` showing account identity data after rename scenario.
- **Important symbols/config**:
  - Format: `login:passwd:UID:GID:GECOS:home:shell`.
  - User entry is `test2:x:1000:1000::/home/test1:/bin/sh`.
  - Notable: login is `test2`, but home remains `/home/test1`.
- **Dependencies**:
  - Must pair with `/etc/shadow` entry of same login (`test2`).
  - Primary GID `1000` must exist in `group` (`test1` group does).
- **Integration role**:
  - Central assertion target for `usermod -l` behavior (new login name).
- **Risks/consistency concerns**:
  - Home path not renamed may be intentional; if unexpected, could break scripts assuming `/home/<login>`.
- **Study notes**:
  - Good fixture for distinguishing username rename vs home directory rename (`-d/-m` behavior).

---

### FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user/shadow`

- **Purpose**: Fixture for `/etc/shadow`, validating secure account entry rename alignment with `passwd`.
- **Important symbols/config**:
  - Format: `login:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - Contains `test2:!:@TODAY@:0:99999:7:::`:
    - `!` indicates locked password.
    - `@TODAY@` is a templating token (dynamic day value at test runtime).
- **Dependencies**:
  - Login names must match `/etc/passwd` (`test2` does).
  - Date token likely resolved by test harness before compare.
- **Integration role**:
  - Confirms rename propagated to shadow record and that aging fields are correctly handled.
- **Risks/consistency concerns**:
  - If token substitution fails, deterministic comparison fails.
  - Any mismatch between `passwd`/`shadow` usernames is a critical auth-path inconsistency.
- **Study notes**:
  - `@TODAY@` implies this fixture is not pure static data; test framework likely performs preprocessing/normalization.

