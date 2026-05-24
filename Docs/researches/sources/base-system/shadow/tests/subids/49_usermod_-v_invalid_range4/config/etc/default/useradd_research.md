# Research: sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/config/etc/default/useradd

Source group: `group-007172-a50a99ba7af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/config/etc/default/useradd`

### Purpose
This is a **test fixture** for Shadow’s `usermod`/subid test case (`49_usermod_-v_invalid_range4`). It provides a custom `/etc/default/useradd` to force deterministic defaults during the test.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell; useful to ensure test behavior is not tied to a real shell path.
- `GROUP=10`: default primary group when `-n` semantics apply (per comments).
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow tools that read `/etc/default/useradd` (notably `useradd`; indirectly relevant to tests involving account modifications).
- Behavior depends on parser support for key/value lines and date format (`YYYY-MM-DD`).

### Integration Role
Within this test directory, it likely gets injected as the test environment’s `etc/default/useradd` so account-related commands run with controlled defaults while validating invalid subid range handling.

### Risks / Edge Cases
- `SHELL=/bin/foobar` may be invalid on real systems; safe in isolated tests but problematic if reused outside fixtures.
- `EXPIRE=2007-12-02` is in the past; can trigger immediate-expiry behavior if account creation paths are exercised.
- `HOME=/tmp` may affect permission/cleanup assumptions in tests if home creation is involved.
- Comment says “Similar to DHSELL” (likely typo for `DSHELL`), so comments are not fully authoritative.

### Study Notes
- This file is mainly about **environment control**, not business logic.
- For this test family, separate failures caused by subid validation from failures caused by account defaults (shell/home/expiry side effects).
- When reading test outcomes, verify whether `useradd` defaults are expected to be consulted by the specific command path under test.

