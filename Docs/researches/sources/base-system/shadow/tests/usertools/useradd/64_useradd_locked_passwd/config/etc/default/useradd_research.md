# Research: sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/default/useradd

Source group: `group-007951-0fa4c0e86669`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in the `shadow` test suite (`64_useradd_locked_passwd`). It defines deterministic baseline account settings so the test can verify behavior (especially around locked-password account creation) without relying on host system defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to prove `useradd` consumes config value as-is.
- `GROUP=10`: default primary group only when `-n` is used (per inline comment); otherwise user-private group behavior applies.
- `HOME=/tmp`: default home base.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (old, deterministic).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults come from tool behavior/build config.

### Dependencies
- Parsed by `useradd(8)` from `/etc/default/useradd` in the test environment.
- Semantics depend on `useradd` option interactions (`-n`, `-g`, home creation flags, etc.).
- Date parsing depends on shadow’s accepted `EXPIRE` format.

### Integration role
This file is injected under test-local `config/etc/default/useradd`, overriding system defaults for this scenario. It stabilizes expected values written to account metadata (`/etc/passwd`, `/etc/shadow`, possibly group handling) during the locked-password test flow.

### Risks
- Brittle expectations if `useradd` default-handling rules change (especially `GROUP` + `-n` behavior).
- Nonexistent shell path may fail if future validation becomes stricter.
- Historical expiry date can cause edge-case behavior changes if time/date logic evolves.
- Commented options mean behavior may vary across builds if implicit defaults differ.

### Study notes
- Cross-check with `man useradd` for precedence: CLI flags vs `/etc/default/useradd`.
- In this test family, verify which assertions are about password lock state vs unrelated default fields.
- If investigating failures, inspect generated passwd/shadow entries first, then map back to these keys.

