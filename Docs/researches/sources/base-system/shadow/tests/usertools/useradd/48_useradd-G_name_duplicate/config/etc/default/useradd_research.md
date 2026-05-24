# Research: sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/default/useradd

Source group: `group-007887-10ccae3d8d2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in the `48_useradd-G_name_duplicate` scenario.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and independent of host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful to detect whether defaults are actually read/applied.
- `GROUP=10`: numeric default primary group when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory path.
- `INACTIVE=12`: default inactive period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving those behaviors at tool defaults.

**Dependencies**
- Parsed by `useradd(8)` (shadow-utils) via `/etc/default/useradd`.
- Indirect dependency on group/account databases for `GROUP=10` resolution.
- Test harness must stage this file at the expected path inside test environment.

**Integration role**
- Acts as input configuration for this specific test case under `tests/usertools/useradd/...`.
- Likely combined with command-line options in the test to validate precedence/interaction between defaults and explicit flags in duplicate-group-name handling.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, which can force immediate-expired accounts if not overridden.
- `SHELL=/bin/foobar` may be nonexistent; can cause failures if code validates shell existence.
- `HOME=/tmp` can create shared-path side effects if test isolation is weak.
- `GROUP=10` assumes that GID exists in fixture NSS/group data; otherwise behavior may vary.

**Study notes**
- For this test family, check how `-G`, `-g`, and `-n` precedence interacts with `GROUP` from defaults.
- Verify whether failure/success expectations depend on parser acceptance of these defaults versus actual account creation constraints.
- Compare with neighboring test fixtures to identify which fields are deliberately changed per scenario.

