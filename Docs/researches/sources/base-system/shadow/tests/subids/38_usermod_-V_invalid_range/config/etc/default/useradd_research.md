# Research: sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/default/useradd

Source group: `group-007128-0ef583a38e7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used by Shadow’s `subids` test case `38_usermod_-V_invalid_range`. It provides deterministic `useradd(8)` defaults inside the test environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: deliberately nonstandard shell path.
- `GROUP=10`: default primary group when `-n` is used (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: password-expiry grace period before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date (explicit, old date).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

### Dependencies
- Consumed by Shadow tooling that parses `/etc/default/useradd` (primarily `useradd`; potentially shared config-loading paths relevant to test setup).
- Depends on test harness mounting/copying this file into a controlled `etc/default/useradd` path for the case.

### Integration role
Acts as environment configuration for the specific subids/usermod test scenario; likely establishes reproducible account-creation defaults so the `usermod -V invalid range` behavior is tested under fixed baseline settings.

### Risks / edge considerations
- Nonexistent shell (`/bin/foobar`) can trigger failures if shell validation is exercised unexpectedly.
- `EXPIRE=2007-12-02` may force immediate expiration semantics in flows that create/check accounts.
- `HOME=/tmp` can create side effects if tests touch real filesystem state rather than isolated temp roots.
- `GROUP=10` assumes a specific group mapping convention (comment references Debian).

### Study notes
- Verify in nearby test scripts whether this fixture is directly used by `usermod` logic or only as generic account baseline.
- Cross-check with Shadow code/tests that parse `/etc/default/useradd` to confirm which keys are actually read in this case.
- Compare with adjacent `subids` fixtures to identify which values are intentionally “invalid/odd” versus just inherited defaults.

