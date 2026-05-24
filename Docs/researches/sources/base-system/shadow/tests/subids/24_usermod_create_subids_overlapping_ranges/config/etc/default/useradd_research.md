# Research: sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/config/etc/default/useradd

Source group: `group-007072-f64d0016f121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/config/etc/default/useradd`

- **Purpose**: Test fixture for `useradd` defaults used in the `shadow` subids test case `24_usermod_create_subids_overlapping_ranges`. It defines deterministic account-creation defaults so test behavior is reproducible.
- **Important symbols/configuration**:
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify defaults are read/applied rather than relying on host defaults.
  - `GROUP=10`: fixed default group ID when `-n` behavior is involved.
  - `HOME=/tmp`: predictable home base for created users in test context.
  - `INACTIVE=12`: password inactivity lockout default.
  - `EXPIRE=2007-12-02`: fixed default account expiry date.
  - `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so they should not influence behavior.
- **Dependencies**: Consumed by `useradd(8)` / related shadow tooling during the test run; behavior depends on parser support for `/etc/default/useradd` and date parsing (`YYYY-MM-DD`).
- **Integration role**: Provides environment/config input for a subids overlap scenario test, helping isolate whether `usermod`/subid logic behaves correctly under explicit account defaults.
- **Risks / edge cases**:
  - Nonexistent shell (`/bin/foobar`) may break account usability outside test assumptions.
  - Hard-coded historical expiry date could cause immediate expired-state behavior; this may be intentional but can couple test outcomes to account-aging logic.
  - `HOME=/tmp` may interact with filesystem permissions/cleanup in shared test environments.
- **Study notes**:
  - Treat this as **test data**, not production guidance.
  - When debugging failures, verify which fields are actually consumed in this specific test path (subids overlap logic may only be indirectly affected by most defaults).
  - Check neighboring test harness files for how this config is mounted/injected and whether host `/etc/default/useradd` is isolated.

