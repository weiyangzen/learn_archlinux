# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_defaults/useradd.default

Source group: `group-007317-9d008de351f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/02/useradd_change_defaults/useradd.default`

**Purpose**
- Test fixture for `useradd` defaults in Shadow’s usertools test suite.
- Provides a nonstandard defaults file to verify that `useradd` reads and applies configured defaults (shell, group, home, inactivity, expiry, mail spool behavior).

**Important symbols / configuration**
- `SHELL=/usr/bin/foobar`: intentionally unusual default shell to make config application easy to detect in tests.
- `GROUP=1`: fixed primary group when `-n` behavior path is exercised (per comments).
- `HOME=/var/tmp`: overrides usual `/home` baseline.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=1979-11-24`: explicit account expiration date (historical/past date, likely to force deterministic edge behavior).
- `SKEL=/etc/skel`: skeleton files source.
- `CREATE_MAIL_SPOOL=no`: disables mailbox creation.

**Dependencies**
- Consumed by Shadow `useradd(8)` defaults-loading logic in tests.
- Semantics depend on `useradd` option interactions described in comments (`-n`, `-g`).
- Environment must have referenced paths/groups meaningful enough for test expectations (`/etc/skel`, group id `1`, shell path string handling).

**Integration role**
- Acts as input data in `tests/usertools/02/useradd_change_defaults`, likely paired with assertions on created account attributes and side effects.
- Helps validate parsing of both active keys and commented reference defaults.

**Risks / edge cases**
- `SHELL=/usr/bin/foobar` may be nonexistent; safe for parsing tests but risky if test expects executable shell validation behavior.
- `EXPIRE=1979-11-24` is always in the past, which can cause immediate-expiry outcomes and brittle assumptions if test intent is not explicit.
- `GROUP=1` is distro/environment-sensitive if group mappings differ.
- `HOME=/var/tmp` may interact with cleanup logic or permission differences in test environments.

**Study notes**
- Comments document expected semantics and default behavior boundaries; useful for mapping test intent to `useradd` flags.
- Verify in companion test scripts which fields are asserted vs merely present in fixture.
- Pay attention to whether test checks raw parsing, runtime validation, or resulting passwd/shadow/group entries.

