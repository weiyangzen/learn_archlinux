# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_default_EXPIRE/useradd.default

Source group: `group-007312-95b0eee3e888`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/02/useradd_change_default_EXPIRE/useradd.default`

**Purpose**
- Test fixture for `useradd(8)` default configuration in a Shadow test case focused on changing/handling default `EXPIRE`.
- Provides deterministic baseline values so the test can assert behavior against known defaults.

**Important symbols / configuration**
- `SHELL=/bin/sh`: default login shell.
- `GROUP=100`: default group id used when `-n` behavior applies (per comments).
- `HOME=/home`: default base home directory.
- `INACTIVE=-1`: disables automatic permanent disable-after-password-expiry behavior.
- `EXPIRE=1979-11-24`: key override in this fixture; sets a concrete default account expiry date.
- `SKEL=/etc/skel`: skeleton directory for new home initialization.
- `CREATE_MAIL_SPOOL=no`: disables mail spool creation for new accounts.
- Commented block mirrors canonical `useradd` defaults and explains semantics; active assignments at bottom are what matter for test execution.

**Dependencies**
- Consumed by Shadow `usertools` test harness and `useradd` default-reading logic.
- Relies on `useradd` parsing rules for date format (`YYYY-MM-DD`) and key/value config file semantics.

**Integration role**
- Acts as input state for test `02/useradd_change_default_EXPIRE`, likely validating that default expiry handling is read/applied/changed correctly.
- Keeps test isolated from host `/etc/default/useradd` by supplying controlled defaults.

**Risks / edge cases**
- Historical date (`1979-11-24`) may intentionally force “already expired” semantics; fragile if test assumptions about expiry interpretation change.
- Locale/timezone/date parsing differences could affect comparisons if code paths convert to epoch/time boundaries.
- Hardcoded `GROUP=100` is distro-convention-dependent outside test sandbox (safe only if fully isolated).

**Study notes**
- Distinguish comments (documentation) from active values (effective config at file end).
- In related test files, check how `EXPIRE` is asserted (string equality vs computed expiry state), since that determines brittleness.
- Verify whether test resets/overrides system defaults to avoid host contamination.

