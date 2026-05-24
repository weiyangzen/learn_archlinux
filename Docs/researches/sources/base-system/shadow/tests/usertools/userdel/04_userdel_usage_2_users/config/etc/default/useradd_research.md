# Research: sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/default/useradd

Source group: `group-007991-9dc655dc9d01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `userdel` test case (`04_userdel_usage_2_users`), providing a controlled `/etc/default/useradd` input.
- Defines deterministic defaults that `useradd` would apply when creating users used by the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify defaults are read/applied rather than inherited from host defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Parsed by `useradd(8)` from Shadow (`/etc/default/useradd` semantics).
- Interacts with user/group/account metadata handling in test environment (passwd/shadow/group state files created during tests).

**Integration role**
- Supports a `userdel` usage test indirectly: users are typically created first (using these defaults), then removed; this fixture helps validate behavior with known account attributes.
- Lives under test-local `config/`, indicating it should be staged into an isolated test root, not host `/etc`.

**Risks**
- If accidentally applied to a real system, settings are unsafe/unexpected:
  - invalid shell (`/bin/foobar`)
  - home base `/tmp`
  - forced old expiration date.
- Test fragility if test harness does not isolate config paths correctly (host-dependent behavior may leak in).

**Study notes**
- In this file, `GROUP` is only relevant for `-n`; otherwise `useradd` may create per-user primary groups.
- Presence of deliberately odd values is a strong signal this file is designed to test config consumption paths, not realistic provisioning defaults.

