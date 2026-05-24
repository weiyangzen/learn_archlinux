# Research: sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/default/useradd

Source group: `group-007699-7bcade3048cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` default configuration in the Shadow test suite (`01_useradd_usage`). It defines controlled defaults so usage/behavior can be validated deterministically.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`
  - Default login shell for new users in this fixture.
- `GROUP=10`
  - Default primary group when `-n` is specified (per comments); otherwise normal behavior is user-private group unless `-g` is set.
- `HOME=/tmp`
  - Default base home directory.
- `INACTIVE=12`
  - Days after password expiry before account disable.
- `EXPIRE=2007-12-02`
  - Default account expiration date.
- Optional/disabled examples:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by Shadow `useradd` logic reading `/etc/default/useradd`.
- Interacts with system/group/account semantics expected by `useradd`:
  - shell path validity
  - group id existence
  - date parsing for `EXPIRE`
  - password aging policy handling for `INACTIVE`.

### Integration Role
Located under `tests/.../config/etc/default/useradd`, so this is likely injected into a test environment as the effective `/etc/default/useradd` to verify CLI/config behavior rather than production defaults.

### Risks
- Values are intentionally atypical (`/bin/foobar`, very old `EXPIRE` date) and can cause immediate account usability issues if used outside isolated tests.
- `GROUP=10` assumes a specific group mapping; portability depends on test harness isolation.
- Date-format handling is sensitive; parser differences could cause cross-version test fragility.

### Study Notes
- Comments encode expected precedence behavior (`-n`, `-g`, user-private groups), useful for deriving test assertions.
- Good file to trace when mapping config keys to `useradd` flags/default resolution paths.
- Compare with other `useradd` test fixtures to identify which defaults are being exercised vs. intentionally invalid edge values.

