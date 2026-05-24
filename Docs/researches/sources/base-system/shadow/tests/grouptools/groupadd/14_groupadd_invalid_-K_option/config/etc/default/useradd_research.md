# Research: sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/default/useradd

Source group: `group-006064-6133687460dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` values inside the `groupadd` test case tree (`14_groupadd_invalid_-K_option`). It provides deterministic defaults for account-creation-related behavior during the test environment run.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group ID when `useradd -n` behavior is relevant.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date).
- Commented optional knobs:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd(8)` default-config logic (from shadow tools).
- Depends on test harness wiring that maps this fixture to `/etc/default/useradd` for the case.
- Semantics align with shadow’s config parser for key/value + comments.

### Integration role
- Acts as controlled baseline config within this specific test directory.
- Even though the case name is about `groupadd` invalid `-K`, this file suggests the scenario may include shared account/group defaults or parser/environment setup reused by grouptools tests.

### Risks / edge cases
- `SHELL=/bin/foobar` may be intentionally invalid; if reused outside isolated test context, it can cause user creation/login-shell issues.
- `EXPIRE=2007-12-02` guarantees an expired default in modern runs; useful for tests, risky if accidentally applied broadly.
- `GROUP=10` embeds distro-specific expectation (historically “users” on some systems).
- Presence of commented options means tests may implicitly validate defaults when options are absent.

### Study notes
- Verify in adjacent test scripts whether this file is consumed directly by `groupadd` flow or only as environment scaffolding.
- Check how `-K` handling interacts with defaults from files vs command-line overrides.
- Compare with neighboring fixture variants to identify exactly which keys are meant to trigger/assert behavior.

