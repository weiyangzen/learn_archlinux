# Research: sources/base-system/shadow/tests/usertools/02/config/etc/default/useradd

Source group: `group-007310-41081be3bcc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/02/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` default configuration in the shadow `usertools` test suite. It models `/etc/default/useradd` with one explicit default and several documented-but-disabled defaults.

### Important symbols / configuration
- `SHELL=/bin/sh` (active): default login shell for newly created users.
- Commented optional defaults (not active in this file):
  - `GROUP=100`
  - `HOME=/home`
  - `INACTIVE=-1`
  - `EXPIRE=`
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`
- Comments clarify behavioral rules:
  - `-n` and `-g` interaction for primary group behavior.
  - Difference between low-level `useradd` defaults and higher-level `adduser` conventions.

### Dependencies
- Consumed by shadow `useradd` tooling/tests expecting `/etc/default/useradd` semantics.
- Implicit dependency on `/bin/sh` existing in test runtime.
- Behavior also depends on shadow’s compiled defaults and CLI flags (`-n`, `-g`) when keys are absent/commented.

### Integration role
- Provides deterministic baseline for tests in `tests/usertools/02` while still exercising fallback behavior for most fields (since they are commented out).
- Acts as a compatibility-oriented config (Debian-style commentary, but minimal active setting).

### Risks / edge cases
- Many defaults are commented, so outcomes may vary by platform/build defaults if tests assume specific values.
- Hardcoded shell path may fail in nonstandard rootfs layouts.
- `GROUP=100` is documented as Debian-specific; enabling it blindly in other environments could misassign primary groups.

### Study notes
- Verify how this fixture is mounted/injected into test root (`tests/usertools/02` harness).
- Cross-check expected behavior with `useradd -D` output in this test context.
- Confirm whether tests intentionally validate “missing key fallback” vs explicit defaults for each commented setting.

