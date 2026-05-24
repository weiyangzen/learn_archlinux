# Research: sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/default/useradd

Source group: `group-007907-41bf5d42a124`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config/etc/default/useradd`

### Purpose
This is a test fixture for `useradd(8)` defaults used in the `53_useradd-G_empty` test case. It overrides system-wide `useradd` defaults to force deterministic behavior during the test.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`
- `GROUP=10`
- `HOME=/tmp`
- `INACTIVE=12`
- `EXPIRE=2007-12-02`
- `SKEL` is intentionally commented out.
- `CREATE_MAIL_SPOOL` is intentionally commented out.

Notable inline comments document expected semantics:
- `GROUP` applies when `-n` is specified.
- Without `-n` and `-g`, default behavior is creating a same-name primary group.
- `SHELL` is treated as a low-level default.

### Dependencies
- Consumed by `useradd` (shadow `usertools`) parsing logic for `/etc/default/useradd`.
- Interacts with CLI flags in the test scenario (`-G` behavior is the case focus; this file provides surrounding defaults).
- Depends on test harness path/config injection so this fixture is read instead of host defaults.

### Integration Role
In the `53_useradd-G_empty` test, this file sets baseline defaults so assertions about group-related behavior are isolated from host environment differences (default shell/home/group/expiry/mail-spool policy).

### Risks / Edge Cases
- `SHELL=/bin/foobar` is likely non-existent; if test unexpectedly validates shell existence, behavior could differ.
- `EXPIRE=2007-12-02` is in the past, which may trigger immediate-expiry semantics if account aging is evaluated.
- `GROUP=10` may map to different real group names across distros, so tests must assert numeric/behavioral outcomes, not names.
- Commented `SKEL` and `CREATE_MAIL_SPOOL` can hide assumptions if the test implicitly expects defaults for skeleton files or mail spool creation.

### Study Notes
- This fixture is intentionally “non-production” and biased toward surfacing parsing/option precedence.
- For understanding failures in this test, check precedence between:
  1. command-line options (`-G`, `-g`, `-n`)
  2. `/etc/default/useradd` values
  3. compiled/default policy in shadow’s `useradd` implementation.

