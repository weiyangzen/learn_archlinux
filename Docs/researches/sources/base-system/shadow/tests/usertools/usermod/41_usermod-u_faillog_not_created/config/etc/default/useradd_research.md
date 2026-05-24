# Research: sources/base-system/shadow/tests/usertools/usermod/41_usermod-u_faillog_not_created/config/etc/default/useradd

Source group: `group-008176-76d93a7c039f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/41_usermod-u_faillog_not_created/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd(8)` defaults within the `usermod` test case `41_usermod-u_faillog_not_created`.
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path.
- `GROUP=10`: fixed default primary group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Parsed by Shadow `useradd` logic from `/etc/default/useradd`.
- Indirectly affects test setup users that may later be modified by `usermod`.
- Depends on test harness mounting this file at the expected config path inside the test environment.

**Integration role**
- This file is not the behavior-under-test itself; it shapes initial user state in the `41_usermod-u_*` scenario.
- Helps isolate whether `usermod -u` incorrectly creates `faillog`, independent of host defaults.

**Risks / edge concerns**
- Nonexistent shell (`/bin/foobar`) could break account creation if validation is enforced differently across builds.
- `EXPIRE=2007-12-02` means created accounts may be immediately expired; could introduce side effects in unrelated checks.
- `HOME=/tmp` may create collisions or permission/cleanup noise if multiple tests run concurrently.
- Fixed `GROUP=10` assumes predictable group mapping in the test root.

**Study notes**
- Read alongside the specific test driver/assertions for `41_usermod-u_faillog_not_created` to confirm which fields are actually exercised.
- Verify whether the test intentionally relies on these “odd” defaults as guardrails (to catch accidental host-config leakage).

