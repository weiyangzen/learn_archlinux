# Research: sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/default/useradd

Source group: `group-007859-c0a33a03e030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` behavior when reading `/etc/default/useradd`, specifically around default values and an empty `SKEL`.
- Designed to force nonstandard defaults so tests can verify config parsing and precedence over built-in defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new users in this test context.
- `GROUP=10`: default group used with `-n`; comments clarify normal behavior is user-private primary group unless `-n/-g` alters it.
- `HOME=/tmp`: base home directory default.
- `INACTIVE=42`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL=`: explicitly empty skeleton directory path (core of this case).
- `CREATE_MAIL_SPOOL` is commented out, so spool-creation behavior should fall back to tool defaults/runtime config.

**Dependencies**
- Consumed by `useradd(8)` in Shadow test harness.
- Interacts with account creation logic, passwd/shadow aging fields, home directory creation, and skeleton file copy routines.
- Depends on test environment providing isolated config root so these values don’t leak from host defaults.

**Integration role**
- Part of `tests/usertools/useradd/...` scenario `41_useradd_default_default_SKEL`.
- Validates that `useradd` correctly handles an unset/empty `SKEL` while still honoring other defaults from this config.

**Risks / edge cases**
- `SHELL=/bin/foobar` likely nonexistent; if validation behavior changes, tests may fail unexpectedly.
- `EXPIRE=2007-12-02` is far in the past, which can produce immediately expired accounts; intentional but brittle if test assumptions shift.
- `SKEL=` may trigger “no skeleton copy” path or fallback path depending on implementation; behavior differences across versions are likely regression points.
- `HOME=/tmp` can cause collisions/permissions issues if test isolation is weak.

**Study notes**
- For this fixture, verify precedence order: CLI flags > `/etc/default/useradd` > compiled defaults.
- Confirm expected semantics of empty `SKEL` in this Shadow version (skip copy vs fallback).
- Cross-check related assertions in the same test case for shell, expiry, and inactive-field effects to distinguish SKEL-specific failures from general default parsing.

