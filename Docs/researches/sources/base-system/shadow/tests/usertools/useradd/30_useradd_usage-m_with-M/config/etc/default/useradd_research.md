# Research: sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/default/useradd

Source group: `group-007815-1f7936f721ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults in a Shadow test case (`30_useradd_usage-m_with-M`). It provides controlled `/etc/default/useradd` values so the test can validate how `useradd` behaves with `-m` and `-M` under nonstandard defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: forces a clearly nonstandard default shell to make default-shell selection observable.
- `GROUP=10`: default group used when `-n` is specified (per comments).
- `HOME=/tmp`: sets base/default home directory location.
- `INACTIVE=12`: inactivity grace period after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented knobs (documented but inactive):
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by Shadow `useradd` test harness as config input.
- Semantics depend on `useradd(8)` parsing rules for `/etc/default/useradd`.
- Behavior may also rely on system/group database expectations (e.g., group id `10` existing in test environment/mocked DB).

### Integration role
- Acts as deterministic baseline config for the specific `-m`/`-M` usage test.
- Helps isolate option behavior from host defaults by overriding shell/home/expiry/group policy.

### Risks / edge cases
- `EXPIRE=2007-12-02` is historically expired; if test assertions are not scoped, it can cause account-state side effects unrelated to `-m`/`-M`.
- `SHELL=/bin/foobar` likely does not exist; acceptable for parsing/default tests, but risky if execution/login validation is in scope.
- `GROUP=10` can be environment-sensitive if numeric group mapping differs.
- `HOME=/tmp` may mask normal home path logic and permission assumptions.

### Study notes
- Compare this fixture with sibling test configs to see which variables are intentionally changed for `-m` vs `-M` assertions.
- Confirm whether test validates only written account fields or also filesystem effects (home dir creation suppression/creation).
- Track precedence: CLI flags vs `/etc/default/useradd` vs internal defaults.

