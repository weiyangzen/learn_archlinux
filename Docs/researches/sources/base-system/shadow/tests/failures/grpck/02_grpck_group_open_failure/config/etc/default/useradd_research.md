# Research: sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/default/useradd

Source group: `group-005329-953ca126901b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/default/useradd`

- **Purpose**
  - Test-fixture version of `/etc/default/useradd` for the Shadow test scenario `grpck_group_open_failure`.
  - Provides deterministic `useradd(8)` defaults inside the test config tree, not a production-safe system default.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path (likely to avoid relying on host defaults or to stress error paths).
  - `GROUP=10`: fixed default group ID when `useradd -n` behavior applies.
  - `HOME=/tmp`: test-local default home base.
  - `INACTIVE=12`: password-expiry disable window.
  - `EXPIRE=2007-12-02`: explicit historical expiry date (useful for deterministic aging/expiry behavior).
  - `SKEL` and `CREATE_MAIL_SPOOL` are commented, so default internal behavior applies unless overridden elsewhere.

- **Dependencies**
  - Consumed by Shadow’s `useradd` logic when this file is present in the test root.
  - Semantics depend on Shadow config parsing and date handling.
  - No direct evidence in this snippet that `grpck` itself reads this file.

- **Integration role**
  - Part of the per-test `config/etc/...` overlay used to construct an isolated environment for failure testing.
  - Helps keep account-creation defaults stable during test execution, reducing host-environment variance.

- **Risks / gotchas**
  - Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE`) and could break real account creation if reused outside tests.
  - If tests accidentally depend on these specific odd defaults, behavior may become brittle when defaults/parser rules change upstream.

- **Study notes**
  - For this failure case, verify whether `useradd` is invoked as setup/teardown or merely environment noise.
  - Correlate with sibling files in `config/etc/` (especially group/passwd fixtures) to see what actually triggers `grpck` “group open failure.”
  - Track parsing expectations: accepted date format, handling of missing shell binary, and `GROUP` behavior under `-n` vs default mode.

