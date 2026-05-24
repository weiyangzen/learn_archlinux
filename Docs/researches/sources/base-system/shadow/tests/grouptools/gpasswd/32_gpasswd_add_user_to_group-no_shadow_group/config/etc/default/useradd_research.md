# Research: sources/base-system/shadow/tests/grouptools/gpasswd/32_gpasswd_add_user_to_group-no_shadow_group/config/etc/default/useradd

Source group: `group-005864-0fed1bd6fe26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/32_gpasswd_add_user_to_group-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` suite behavior, providing a controlled `/etc/default/useradd` during `gpasswd` test case `32_gpasswd_add_user_to_group-no_shadow_group`.
- Forces deterministic account-creation defaults so test setup is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for `useradd`.
- `GROUP=10`: default primary group when `-n` behavior applies (per comments).
- `HOME=/tmp`: base/default home directory path.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` from the `shadow` tools.
- Test harness must stage this file at `/etc/default/useradd` inside its test environment/container/chroot.

**Integration role**
- Indirectly supports a `gpasswd` test by shaping how users are created in setup steps.
- Ensures group/user state is created under known defaults before group membership mutation is exercised.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be intentionally nonstandard; if environment validates shell existence strictly, setup could fail.
- `EXPIRE=2007-12-02` is in the past; account creation/login behavior may be affected if expiry is enforced in the setup path.
- `HOME=/tmp` and `GROUP=10` can collide with host assumptions if test isolation is weak.

**Study notes**
- For this test family, verify whether user creation is part of preconditions and whether these defaults are actually consumed versus overridden by CLI flags.
- Cross-check sibling test fixtures for pattern consistency (`no_shadow_group` scenario likely depends on deterministic but atypical defaults).

