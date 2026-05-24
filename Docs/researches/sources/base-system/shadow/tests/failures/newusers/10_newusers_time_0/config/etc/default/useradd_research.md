# Research: sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/default/useradd

Source group: `group-005405-1cd8001b0d08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/default/useradd`

**Purpose**
- Test fixture for shadow’s `newusers` failure scenario, providing a custom `/etc/default/useradd`.
- Encodes explicit defaults (shell, group, home, inactivity, expiry date) so test behavior is deterministic.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for validating how account creation handles default shell values.
- `GROUP=10`: fixed default primary group when `-n` behavior applies.
- `HOME=/tmp`: overrides usual home base to a test-safe location.
- `INACTIVE=12`: grace period after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiry date, likely central to the `time_0` scenario.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document available knobs but are inactive in this fixture.

**Dependencies**
- Parsed by shadow account-management tools (`useradd` defaults format), and indirectly by `newusers` when creating accounts.
- Depends on test environment honoring this file as `/etc/default/useradd` (likely via chroot/fixture config staging).

**Integration role**
- Acts as input config for a failure-focused test case under `tests/failures/newusers/...`.
- Helps validate date/time-related account attribute handling with known baseline defaults.

**Risks / edge cases**
- Hardcoded past date (`2007-12-02`) can produce behavior sensitive to clock interpretation; this is probably intentional but brittle if parsing rules change.
- Invalid shell path may fail differently across environments if shell validation policy differs.
- Assumes group ID `10` exists or that missing-group behavior is part of expected failure.

**Study notes**
- Compare with neighboring `newusers` failure fixtures to isolate what `time_0` specifically targets (date parsing vs account expiry logic).
- Trace where test harness injects this file and what assertions are made (error code, message, account fields).

