# Research: sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/data/gshadow

Source group: `group-007912-397bb97e6a6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/data/group`

**Purpose**
- Test fixture for `/etc/group` state used by `useradd` test case `54_useradd_no_shadow_file`.
- Provides baseline group database including system groups and one regular group `foo` (GID 1000).

**Important symbols / configuration**
- Format: `group_name:passwd_field:gid:members`.
- System groups span low GIDs (`0..102` with gaps), plus `nogroup` (`65534`) and user-like `foo:x:1000:`.
- Supplementary memberships are explicitly seeded (`bin`, `adm`, `man`, `cdrom` include member `foo`).

**Dependencies**
- Must stay consistent with paired fixtures:
  - `gshadow` group names/GIDs and membership mirrors.
  - `passwd` primary GID references (e.g., `foo` user uses GID `1000`).

**Integration role**
- Used by test harness as initial NSS-local group state before invoking `useradd`.
- Helps verify behavior when normal group data exists even if shadow-related files are missing/altered (per test name).

**Risks**
- Divergence from `gshadow` membership can produce false failures unrelated to target behavior.
- Editing GIDs referenced in `passwd` can break assumptions about primary groups.
- Presence of `foo` in multiple member lists may mask membership-update regressions.

**Study notes**
- Check whether test asserts preservation vs mutation of pre-existing memberships.
- Track how `useradd` handles group db writes when shadow file conditions are abnormal.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow` aligned to the same group universe as `group`.
- Encodes administrative/security-side group metadata for test setup.

**Important symbols / configuration**
- Format: `group_name:encrypted_passwd:admins:members`.
- Most entries use `*` (locked/no usable group password); `foo:!::` is explicitly locked.
- `crontab` and `Debian-exim` use `x` in password field (distinct from `*`/`!` semantics).

**Dependencies**
- Must mirror group names and membership from `group`.
- Consumed by shadow-utils logic paths that reconcile group and gshadow consistency.

**Integration role**
- Provides shadow-group state for the same test scenario; enables validation of how tools behave when shadow account files are partially missing but group-shadow metadata exists.

**Risks**
- Inconsistent member/admin fields vs `group` can trigger repair/validation code paths and obscure the intended no-shadow-file behavior.
- Mixed password markers (`*`, `x`, `!`) may unintentionally broaden coverage if assertions are too loose.

**Study notes**
- Useful to inspect whether test expects strict pass-through of gshadow entries or regeneration.
- Compare treatment of `x` markers for service groups against parser/writer behavior.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/data/passwd`

**Purpose**
- Baseline `/etc/passwd` fixture for the `useradd` test case.
- Supplies existing users, shells, homes, and UID/GID map before test execution.

**Important symbols / configuration**
- Format: `user:passwd:uid:gid:gecos:home:shell`.
- Includes typical system users plus:
  - `foo:!:1000:1000::/tmp/foo:/bin/foobar` (nonstandard shell, locked password marker).
  - `Debian-exim` service account with `/bin/false`.
  - `nobody` at `65534`.
- `foo`’s primary GID `1000` matches `group` entry `foo:x:1000:`.

**Dependencies**
- Cross-file consistency with `group`/`gshadow` is critical (UID/GID and named principals).
- Test harness likely overlays this with missing/altered shadow-account files (per test path/name).

**Integration role**
- Acts as source of truth for account identities while `useradd` operations are exercised.
- Enables assertions on whether useradd preserves existing accounts and writes correct new entries under missing-shadow conditions.

**Risks**
- Nonstandard shell `/bin/foobar` may trigger validation differences depending on build/runtime options.
- Locked password markers in `passwd` (`!`) can affect code paths if shadow fallback logic is involved.
- Small fixture size may omit edge cases around duplicate UID/GID or malformed fields.

**Study notes**
- Validate whether test is about creating another user or handling existing `foo`.
- Watch for fallback behavior when shadow file is absent: does tool write hashes to `passwd` field or keep lock marker patterns unchanged?

