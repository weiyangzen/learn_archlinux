# Research: sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/config/etc/default/useradd

Source group: `group-007032-f8c511c9b4f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd` defaults inside a Shadow test case (`14_useradd_invalid_subuid_configuration3`).
  - Provides a controlled `/etc/default/useradd` so test behavior is deterministic while validating error handling in the broader subids scenario.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path.
  - `GROUP=10`: fixed default primary group when `-n` behavior is involved.
  - `HOME=/tmp`: default home base path override.
  - `INACTIVE=12`: post-password-expiry disable window.
  - `EXPIRE=2007-12-02`: explicit account expiry default (historical date).
  - Commented options left inactive: `SKEL`, `CREATE_MAIL_SPOOL`.

- **Dependencies**
  - Parsed by Shadow’s `useradd(8)` default-config logic (`/etc/default/useradd` semantics).
  - Coupled to test harness layout that injects this config under `config/etc/default/`.

- **Integration role**
  - Acts as environment input for the specific subids test case rather than production config.
  - Helps isolate whether failures/outputs come from subuid/subgid validation versus default-account-field handling.

- **Risks / edge effects**
  - `EXPIRE=2007-12-02` can cause immediate-expired accounts, potentially masking other assertions if not expected.
  - `SHELL=/bin/foobar` may trigger warnings/errors on systems validating shell existence.
  - `HOME=/tmp` and fixed `GROUP=10` are distro/environment-sensitive defaults and can affect portability if assumptions leak outside the fixture.

- **Study notes**
  - When reading this test, verify which assertions are about subid invalidity versus generic `useradd` defaults.
  - Check whether the test expects success-with-warnings or hard failure when shell/expiry defaults are applied.
  - Treat this file as a deterministic test input, not a normative default template.

