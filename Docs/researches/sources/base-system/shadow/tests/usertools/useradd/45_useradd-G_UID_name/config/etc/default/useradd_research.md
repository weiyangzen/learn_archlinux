# Research: sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/default/useradd

Source group: `group-007875-6847dafc919f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` behavior, specifically a custom `/etc/default/useradd` used in the `45_useradd-G_UID_name` test scenario. It forces deterministic defaults so the test can verify option interactions (`-G`, UID handling, group behavior, naming) against non-standard baseline values.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally nonstandard default login shell to confirm `useradd` reads config rather than hardcoded `/bin/sh`/`/bin/bash`.
- `GROUP=10`: default primary group ID used when `-n` is involved (as comments note); helps test group-selection branches.
- `HOME=/tmp`: default home prefix for new users.
- `INACTIVE=12`: default inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date to test date propagation/parsing.
- Commented knobs:
  - `SKEL` (skeleton dir copy source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by `useradd(8)` from shadow tools during test execution.
- Semantics depend on shadow’s config parser and option precedence logic (`-n`, `-g`, and default user-group creation behavior).
- Indirectly depends on test harness mounting/pointing `etc/default/useradd` into the test root.

### Integration Role
Acts as controlled input in repository test data under `tests/usertools/useradd/.../config/`, enabling reproducible assertions for how command-line flags override or combine with defaults from config files.

### Risks / Edge Cases
- `EXPIRE=2007-12-02` is far in the past, which can create immediate-expiry outcomes; good for testing but fragile if assertions assume active accounts.
- `SHELL=/bin/foobar` may not exist in some environments; safe as config data, but runtime validation behavior may vary across builds/configuration.
- `GROUP=10` is distro/environment sensitive if the test unexpectedly consults host group DB instead of isolated fixtures.
- Date-format parsing (`YYYY-MM-DD`) can surface locale/parser differences in older/newer shadow versions.

### Study Notes
- This file is not production guidance; it is adversarial/explicit fixture data.
- When reviewing related tests, check precedence matrix:
  1. CLI flags (`-g`, `-n`, `-d`, `-s`, etc.)
  2. `/etc/default/useradd` values
  3. compiled defaults
- Verify whether the test root fully isolates NSS/group lookups to avoid host contamination.

