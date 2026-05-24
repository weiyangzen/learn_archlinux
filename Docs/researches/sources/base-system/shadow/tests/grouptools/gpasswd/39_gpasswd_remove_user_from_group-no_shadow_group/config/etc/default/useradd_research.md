# Research: sources/base-system/shadow/tests/grouptools/gpasswd/39_gpasswd_remove_user_from_group-no_shadow_group/config/etc/default/useradd

Source group: `group-005892-0b9463694a06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/39_gpasswd_remove_user_from_group-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd`, providing deterministic `useradd(8)` defaults inside a Shadow test scenario (`gpasswd` group-removal case without a `shadow` group).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally unusual/nonstandard in tests).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` for skeleton files directory.
  - `CREATE_MAIL_SPOOL` behavior toggle.

**Dependencies**
- Parsed by Shadow `useradd` tooling and its config-reading logic.
- Semantics depend on `useradd(8)` option precedence (CLI flags vs defaults file).
- Implicitly tied to system/group database state in test rootfs.

**Integration role**
- Part of per-test config tree under `tests/.../config/etc/default/`, likely mounted/copied into an isolated test environment.
- Supports reproducible account-creation defaults that may influence setup users/groups used by the `gpasswd` test.

**Risks**
- `SHELL=/bin/foobar` likely invalid on real systems; safe only in controlled tests.
- `EXPIRE=2007-12-02` makes created accounts immediately expired relative to modern dates.
- `GROUP=10` assumes a specific GID convention; portability risk across distros/environments.
- `HOME=/tmp` could cause unexpected file placement/collisions if fixture leaks outside test isolation.

**Study notes**
- Verify whether this specific `gpasswd` test invokes `useradd` directly or inherits users from shared setup.
- Check `useradd` parser behavior for old date formats and precedence with explicit CLI flags.
- Compare this fixture with sibling test fixtures to identify which defaults are intentionally varied for coverage.

