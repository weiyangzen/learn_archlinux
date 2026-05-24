# Research: sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/config/etc/default/useradd

Source group: `group-008116-0bada1c5ac79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools test suite: a synthetic `/etc/default/useradd` used in `usermod` test case `26_usermod-e-1`.
- Provides deterministic non-default account creation defaults so the test can verify behavior against known baseline values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell value to make default-shell usage easy to detect in tests.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home root for newly created users.
- `INACTIVE=12`: password-expiry grace/inactive days before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options show optional knobs not active in this fixture: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by Shadow `useradd`/`usermod` tooling via the standard `/etc/default/useradd` mechanism.
- Depends on parser behavior for key-value lines and comments in this format.
- Test harness likely overlays this file into an isolated test root (`config/etc/default/useradd` path pattern).

**Integration role**
- Establishes baseline account defaults that interact with `usermod` test actions.
- For a test named `usermod-e-1`, this file likely provides a pre-set `EXPIRE` default to validate how `usermod -e -1` handles clearing/overriding expiration (inference from naming; exact assertions are outside this snippet).

**Risks / edge cases**
- Date format sensitivity: `EXPIRE=2007-12-02` assumes parser accepts ISO-like format.
- Nonexistent shell path (`/bin/foobar`) is useful for testing but invalid in real deployments.
- Semantics of `GROUP` only apply under specific `useradd` flags (`-n`), so misuse can cause misleading test expectations.

**Study notes**
- Correlate with the test script for `26_usermod-e-1` to confirm which fields are asserted versus just fixture noise.
- Verify whether the test checks only `usermod` effects or also inherited defaults from `useradd`.
- Compare with neighboring test fixtures to identify which defaults are varied to trigger each scenario.

