# Research: sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/default/useradd

Source group: `group-007260-45fa2583f5ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in the Shadow test suite (`subids` scenario `71_useradd_subids_for_system`).
- Provides deterministic `/etc/default/useradd` values so test behavior does not depend on host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new users.
- `GROUP=10`: default primary group when `-n` behavior applies (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options.

**Dependencies**
- Consumed by `useradd` logic that reads `/etc/default/useradd`.
- Coupled to this test’s local config root (`config/etc/default/useradd`) rather than system-global config.

**Integration role**
- Acts as input data for the system/subid user-creation test path.
- Nonstandard values likely force visible, assertable outcomes in test expectations (inference from unusual values like `/bin/foobar` and past `EXPIRE`).

**Risks / gotchas**
- `EXPIRE=2007-12-02` can immediately create expired accounts if applied literally.
- `SHELL=/bin/foobar` is likely nonexistent; could break login-related checks if a test accidentally executes runtime shell validation.
- `HOME=/tmp` may cause collisions or cleanup issues across parallel tests if isolation is weak.
- `GROUP=10` assumes stable group mapping in test environment.

**Study notes**
- When reading related test logic, check which fields are expected to be honored for *system* users vs regular users.
- Verify whether test harness mounts/chroots this file into `/etc/default/useradd` and whether CLI flags override these defaults in this case.
- Cross-check assertions for expiry/inactive behavior, since fixture includes both values.

