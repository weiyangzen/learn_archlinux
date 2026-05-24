# Research: sources/base-system/shadow/tests/subids/51_usermod_-v_invalid_range6/config/etc/default/useradd

Source group: `group-007180-3968fba76665`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/51_usermod_-v_invalid_range6/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used by a Shadow test case (`51_usermod_-v_invalid_range6`). It provides deterministic default account-creation settings so test behavior is reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to ensure defaults are read from fixture rather than host environment assumptions.
- `GROUP=10`: default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date (historical/fixed for test determinism).
- Commented options:
  - `SKEL` (skeleton directory) not set.
  - `CREATE_MAIL_SPOOL` not set.

### Dependencies
- Consumed by Shadow tools/tests that parse `/etc/default/useradd` semantics (`useradd`, and potentially related account-management paths in test harness).
- Depends on test harness mounting/redirecting config root to this fixture path.

### Integration role
Part of per-test isolated config under `tests/subids/.../config/etc/default/`. It helps decouple test execution from system `/etc/default/useradd`, especially when validating CLI behavior around user/account metadata.

### Risks
- `SHELL=/bin/foobar` can cause failures if a code path validates shell existence unexpectedly.
- Fixed past `EXPIRE` may trigger expiry-related side effects if test scope broadens beyond current assertions.
- `HOME=/tmp` could mask home-directory handling issues compared to typical `/home`.

### Study notes
- The file appears generic and may not be the direct focus of `-v invalid range` logic; it likely stabilizes environment.
- When tracing failures, verify whether the test harness actually points tools to this fixture vs host defaults.

