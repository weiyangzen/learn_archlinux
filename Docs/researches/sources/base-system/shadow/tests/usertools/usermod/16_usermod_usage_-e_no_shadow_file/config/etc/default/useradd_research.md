# Research: sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/default/useradd

Source group: `group-008076-c69b90e8552a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `/etc/default/useradd` used in a `usermod` test case (`16_usermod_usage_-e_no_shadow_file`).
  - Provides deterministic defaults so the test can validate behavior when `usermod -e` is exercised and `/etc/shadow` is absent.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify parsing/propagation without relying on host defaults.
  - `GROUP=10`: fixed default primary group id when relevant flags are used.
  - `HOME=/tmp`: fixed default home base.
  - `INACTIVE=12`: default inactive-days policy after password expiry.
  - `EXPIRE=2007-12-02`: explicit account expiry default (date parsing surface).
  - Commented optional keys: `SKEL`, `CREATE_MAIL_SPOOL` document additional supported defaults but are inactive here.

- **Dependencies**
  - Consumed by shadow utilities that read `/etc/default/useradd` semantics (at least `useradd`; indirectly relevant to `usermod` test setup/expectations).
  - Depends on parser support for key-value lines and date format `YYYY-MM-DD`.

- **Integration role**
  - Lives under test-local `config/etc/default/useradd`, so it is injected into the test environment rather than system-wide config.
  - Acts as a controlled baseline to isolate the specific `usermod -e`/no-shadow behavior from host machine variability.

- **Risks / edge cases**
  - Hard-coded past date (`2007-12-02`) may create always-expired semantics; good for stress, but can hide regressions if test intent changes.
  - Fake shell path (`/bin/foobar`) can cause failures if any code path validates shell existence unexpectedly.
  - Numeric group id (`10`) may not map to same group name across environments, though tests should avoid name-based assumptions.

- **Study notes**
  - For this test family, distinguish which defaults are merely parsed vs actually applied by `usermod`.
  - Trace whether absence of `/etc/shadow` makes `-e` handling fall back to passwd/shadowless code paths, and whether `EXPIRE` here is referenced or ignored.

