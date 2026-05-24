# Research: sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/default/useradd

Source group: `group-004756-e69f8958867f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` default settings inside a chroot-style test case (`03_useradd--root_useradd.default`).  
It defines deterministic defaults that `useradd --root ...` should consume from `/etc/default/useradd`.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users in this test.
- `GROUP=10`: fallback default group when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by Shadow’s `useradd` implementation (low-level account creation tool).
- Behavior depends on CLI options (`-n`, `-g`, etc.) and on whether account/home creation paths are executed.
- Interacts with other system files in the test root (e.g., passwd/group/skel/mail setup), though those are outside this snippet.

### Integration role
This file is part of a controlled test environment under `tests/chroot/useradd/.../config/etc/default/`.  
It validates that `useradd` correctly reads defaults from the target root’s config instead of host defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may be intentionally non-existent; if useradd validates shell existence, behavior could vary by build/config.
- `EXPIRE=2007-12-02` is long past; expected outcomes depend on whether tests assert raw field write vs. runtime login viability.
- `HOME=/tmp` can cause collisions/permission side effects if test isolation is weak.
- Semantics around `GROUP=10` only apply in specific flag combinations (`-n` path).

### Study notes
- Comments encode intended semantics and are useful for asserting expected behavior in tests.
- Good candidate for cross-checking against the matching test script/assertions to confirm which fields are expected in `/etc/passwd` / shadow entries.
- Keep in mind this is fixture data, not production guidance; unusual values are likely deliberate for observability.

