# Research: sources/base-system/shadow/tests/grouptools/groupmod/34_groupmod_set_password_group_without_shadow_pwd/config/etc/default/useradd

Source group: `group-006287-bff9baad7c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/34_groupmod_set_password_group_without_shadow_pwd/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` under a `shadow` test case focused on `groupmod`.
- Provides deterministic default account-creation settings in the test config tree.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value, useful as a sentinel/default override.
- `GROUP=10`: default primary group ID when applicable (`useradd -n` behavior notes included).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiration before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

**Dependencies**
- Consumed by `useradd(8)`/shadow tooling that reads `/etc/default/useradd`.
- Semantics depend on shadow’s config parsing and account-default logic.

**Integration role**
- Lives inside a specific test scenario directory, so it acts as local test input rather than system-global config.
- Helps isolate behavior in the `groupmod` test suite by pinning default-user policy values.

**Risks / edge cases**
- Stale or unrealistic defaults (`/bin/foobar`, old `EXPIRE` date) are intentional for tests but risky if reused outside test context.
- Comment text mixes distro-specific assumptions (e.g., Debian group note), which may not generalize.

**Study notes**
- For this work item, treat this file as fixture data, not functional groupmod implementation.
- If tracing test behavior, check where this fixture is mounted/copied into runtime and whether `groupmod` indirectly triggers code paths that consult `useradd` defaults.

