# Research: sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/default/useradd

Source group: `group-007899-30c95ea97392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default-policy input (`/etc/default/useradd`) within the `51_useradd_already_exist` scenario.
- Encodes explicit defaults so the test can control account-creation behavior deterministically.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally nonstandard path).
- `GROUP=10`: default primary group only when `-n` is used (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out, so not active in this fixture.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` config-reading logic.
- Depends on test harness wiring this file into the test rootfs/config path as `/etc/default/useradd`.

**Integration role**
- Provides policy defaults for this specific useradd test case.
- Given the case name (`already_exist`), likely used to verify behavior when adding an existing user while defaults are set; this file ensures known baseline values.

**Risks / edge concerns**
- Nonexistent shell (`/bin/foobar`) can trigger validation/path-related behavior depending on code path.
- Hardcoded `EXPIRE` date is very old; may force expired-account logic if defaults are applied.
- `GROUP=10` is distro-assumptive; can differ across environments if not isolated by test harness.
- Commented options may hide behavior differences if upstream defaults change.

**Study notes**
- Confirm whether this test expects defaults to be ignored or consulted when user creation fails due to existing account.
- Cross-check neighboring `useradd` test fixtures for which keys are varied vs held constant.
- Trace parser handling for commented directives and date parsing (`EXPIRE`) in the Shadow source.

