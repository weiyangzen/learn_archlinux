# Research: sources/base-system/shadow/tests/failures/groupmod/03_groupmod_change_group_name_group_rename_failure/config/etc/default/useradd

Source group: `group-005298-e6cd52719f52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupmod/03_groupmod_change_group_name_group_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd`, providing deterministic `useradd(8)` defaults inside a failure-case test environment (`groupmod` rename failure scenario).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally unusual/likely invalid in many systems).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

**Dependencies**
- Consumed by Shadow’s `useradd` implementation and tests that invoke user creation behavior.
- Semantics depend on Shadow’s config parsing and on filesystem/runtime contents (e.g., whether `/bin/foobar` exists, whether GID `10` is defined).

**Integration role**
- Establishes controlled account-default behavior for this test case tree under `tests/failures/.../config`.
- Even though the scenario targets `groupmod`, this file helps keep surrounding account-management defaults explicit and reproducible in the fixture environment.

**Risks / sharp edges**
- `EXPIRE=2007-12-02` is in the distant past, which can force immediate expiry-related behavior and may mask unrelated failures.
- `SHELL=/bin/foobar` can introduce failures unrelated to group rename logic if shell validation/existence is checked.
- `GROUP=10` assumes a specific group mapping; portability risk across distro-like test roots.

**Study notes**
- Verify which tests in this failure suite actually read `/etc/default/useradd` versus merely shipping it in fixture config.
- Check Shadow parser behavior for invalid shell and past `EXPIRE` to distinguish intentional fault injection from incidental noise.
- Cross-check companion fixture files (`/etc/group`, `/etc/passwd`, login defs) to understand whether `GROUP=10` is consistent.

