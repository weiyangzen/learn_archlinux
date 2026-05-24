# Research: sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/config/etc/default/useradd

Source group: `group-007404-7ad650e39fe8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usertools` test `24_usermod_locked_passwd`.
- Provides a non-default `/etc/default/useradd` so test behavior is deterministic and can validate how account defaults interact with user management flows.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: overrides default login shell for new users in this test context.
- `GROUP=10`: default primary group when `useradd -n` is used (instead of per-user private group creation).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay (days) after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document available knobs but are intentionally inactive in this fixture.

**Dependencies**
- Consumed by `useradd(8)` behavior in Shadow utilities.
- Semantics rely on test harness placing this file at `etc/default/useradd` within an isolated test root.
- Indirect coupling with `usermod`/account-lock tests via pre-existing account defaults created by `useradd`.

**Integration role in tests**
- Establishes explicit account defaults before test actions.
- Helps verify tool behavior under unusual/non-production defaults (custom shell path, legacy expiry date, fixed inactive window).
- Supports reproducibility by avoiding host-system `/etc/default/useradd` drift.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be non-existent; if test assumes shell validity, this can trigger failures by design.
- `EXPIRE=2007-12-02` is far in the past, which can make newly created test accounts immediately expired.
- `GROUP=10` assumes group ID meaning in test environment; mismatch may affect expected ownership/group assertions.
- `HOME=/tmp` can collide with cleanup assumptions if tests create real directories/files.

**Study notes**
- This file is clearly fixture data, not production guidance.
- The comments document exact `useradd` option interactions (`-n`, `-g`) worth cross-checking with test assertions.
- For deeper analysis, inspect the corresponding test script in `24_usermod_locked_passwd` to see which of these defaults are asserted versus merely present.

