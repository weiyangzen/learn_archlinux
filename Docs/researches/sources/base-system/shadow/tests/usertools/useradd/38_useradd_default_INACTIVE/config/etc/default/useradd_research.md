# Research: sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/config/etc/default/useradd

Source group: `group-007847-414a58b5c3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` default configuration, used by Shadow’s `usertools/useradd` test case `38_useradd_default_INACTIVE`.  
It sets explicit defaults so the test can verify how `useradd` applies `INACTIVE` (and related defaults) when creating accounts.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users in this test context.
- `GROUP=10`: fallback group behavior when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=42`: key setting under test; days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd` implementation in Shadow utilities during test execution.
- Interacts with account aging/expiration logic (`INACTIVE`, `EXPIRE`) and likely downstream validation via `passwd`/`shadow` entry fields.
- Relies on test harness placing this file at `etc/default/useradd` in an isolated test root.

### Integration role
- Acts as deterministic input for a scenario-focused regression test.
- Validates config-file default precedence versus CLI flags and built-in defaults.
- Helps ensure `useradd` reads and applies `/etc/default/useradd` fields correctly in low-level account creation flows.

### Risks / edge cases
- Hardcoded historical date (`2007-12-02`) may force immediate expiration semantics; good for testing, unsafe as real-system default.
- Nonstandard shell path (`/bin/foobar`) may be invalid outside harness, so behavior must stay isolated to test root.
- `GROUP=10` assumes group ID presence/meaning in fixture environment.
- If parser behavior changes (date format, unknown shell handling), this test may fail for reasons beyond `INACTIVE`.

### Study notes
- Compare this fixture with neighboring `useradd` test fixtures to map per-field behavior isolation.
- Trace test assertions to confirm whether `INACTIVE` is checked in `/etc/shadow` aging fields or via `chage`-style output.
- Useful focal points for source reading: config parser for `/etc/default/useradd`, default resolution order, and CLI override logic.

