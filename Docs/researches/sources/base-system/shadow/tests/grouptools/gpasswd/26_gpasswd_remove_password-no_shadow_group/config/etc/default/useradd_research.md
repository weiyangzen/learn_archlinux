# Research: sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/default/useradd

Source group: `group-005840-142049c7f82d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults inside a `shadow` test scenario (`gpasswd` case with no `shadow_group` file).
- Provides deterministic account-creation defaults in the test’s isolated `/etc` tree.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by `useradd(8)` from shadow-utils.
- Semantics depend on shadow’s config-reading logic and test harness filesystem isolation.
- Indirectly related to `gpasswd` test flow if users/groups are provisioned during setup.

**Integration role**
- Acts as controlled environment input for tests under `tests/grouptools/gpasswd/.../config/etc/default/`.
- Ensures predictable defaults if helper scripts invoke `useradd` while preparing group/password state.

**Risks / edge cases**
- `SHELL=/bin/foobar` may break account setup if shell existence is validated in a given code path.
- `EXPIRE=2007-12-02` is long-expired; can force immediate-expiry behavior depending on test actions.
- `HOME=/tmp` can increase collision/cleanup risk if isolation is weak.
- `GROUP=10` assumes a matching group entry exists in fixture passwd/group data.

**Study notes**
- Verify whether this specific `gpasswd` test actually invokes `useradd` or only carries shared fixture defaults.
- Trace parser behavior for missing `SKEL`/`CREATE_MAIL_SPOOL` (commented values) in this test context.
- Check companion fixture files (`group`, `gshadow`, `passwd`) for consistency with `GROUP=10` and expiry expectations.

