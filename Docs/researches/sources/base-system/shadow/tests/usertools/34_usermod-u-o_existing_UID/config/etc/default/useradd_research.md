# Research: sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/default/useradd

Source group: `group-007444-757e0bed4977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s user tools suite: it provides a controlled `/etc/default/useradd` used during `34_usermod-u-o_existing_UID` so account-creation defaults are deterministic when the test setup invokes `useradd`.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Deliberately nonstandard shell path; useful to prove defaults are read from fixture, not host.
- `GROUP=10`
  - Default primary group only when `useradd -n` is used (per comments).
- `HOME=/tmp`
  - Default home base for new users in this test environment.
- `INACTIVE=12`
  - Password-expiry grace days before account disable.
- `EXPIRE=2007-12-02`
  - Fixed absolute expiry date (historical/past), making behavior explicit and reproducible.
- `SKEL` and `CREATE_MAIL_SPOOL`
  - Present but commented, so default upstream behavior applies unless set elsewhere.

### Dependencies
- Parsed by `useradd(8)` from Shadow.
- Indirectly relevant to `usermod` test flow if test setup creates users first.
- Assumes test rootfs contains expected group id (`10`) and path conventions.

### Integration role
- Lives under test-local `config/etc/default/useradd`, indicating this file is injected into an isolated test root/config overlay rather than system-wide config.
- Supports repository-wide goal of hermetic, host-independent behavior in integration tests.

### Risks / edge cases
- `EXPIRE` in the past can make newly created accounts immediately expired if account validity is checked.
- `SHELL=/bin/foobar` may break login/shell validation in unrelated test paths.
- `HOME=/tmp` can cause cross-test contamination if cleanup/isolation is weak.
- `GROUP=10` is brittle if gid mapping differs in fixture image.

### Study notes
- Comments encode useful behavioral rules (`-n` interaction, default group creation behavior).
- This fixture is intentionally “odd” (fake shell, past expire date), so treat it as a signal for override-detection and deterministic negative/edge-path testing.

