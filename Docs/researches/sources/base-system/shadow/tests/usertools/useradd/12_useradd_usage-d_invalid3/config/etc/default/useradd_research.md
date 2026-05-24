# Research: sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/default/useradd

Source group: `group-007743-097c557ed1b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` default configuration in a specific shadow test case (`12_useradd_usage-d_invalid3`). It provides controlled `/etc/default/useradd` values so test behavior is deterministic.

### Important symbols / configuration
- `SHELL=/bin/foobar`: deliberately nonstandard shell path.
- `GROUP=10`: default primary group when `-n` behavior applies (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical value).
- `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out (not active).

### Dependencies
- Consumed by shadow’s `useradd` config parsing logic.
- Coupled to the test harness layout that overlays `config/etc/default/useradd` for this case.
- Semantics depend on `useradd(8)` option precedence versus defaults.

### Integration role
This file is not general system config; it is a per-test injected default file used to validate `useradd` behavior under unusual defaults during the `usage-d_invalid3` scenario.

### Risks / edge considerations
- Nonexistent shell (`/bin/foobar`) can trigger validation failures or alternate code paths.
- Expire date in the past can force immediate-expired account behavior.
- `HOME=/tmp` and fixed `GROUP=10` are environment-sensitive if test isolation is weak.
- Commented keys (`SKEL`, mail spool) may hide assumptions if test expects implicit defaults.

### Study notes
- Cross-check the matching test script/assertions to confirm which field is the actual trigger for `invalid3`.
- Verify parser behavior for date, integer, and path fields when mixed valid/invalid defaults are present.
- Confirm CLI options in this test override or preserve these defaults as expected.

