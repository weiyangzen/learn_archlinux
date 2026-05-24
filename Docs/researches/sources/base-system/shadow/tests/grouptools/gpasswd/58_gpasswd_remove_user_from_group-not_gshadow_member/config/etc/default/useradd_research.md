# Research: sources/base-system/shadow/tests/grouptools/gpasswd/58_gpasswd_remove_user_from_group-not_gshadow_member/config/etc/default/useradd

Source group: `group-005967-8de97197c122`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/58_gpasswd_remove_user_from_group-not_gshadow_member/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used by Shadow test environment. It defines deterministic `useradd(8)` defaults so account-creation behavior is predictable during the `gpasswd` test scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard default login shell.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd` from Shadow’s account-management tools.
- Relies on test harness wiring this fixture path as effective `/etc/default/useradd` for the test run.

### Integration role
- Provides stable user defaults for setup/fixture account creation in this test tree.
- Indirectly supports `gpasswd` tests by controlling surrounding account metadata and avoiding host-environment drift.

### Risks
- `SHELL=/bin/foobar` may fail if code path validates shell existence; likely intentional to test low-level behavior.
- Expire date is historically in the past (`2007-12-02`), which can force expired-account states if used.
- `HOME=/tmp` and fixed `GROUP=10` are environment-sensitive assumptions if test isolation is weak.

### Study notes
- In this specific `gpasswd` case (“remove user from group, not gshadow member”), this file is likely setup context rather than the core assertion target.
- To understand actual impact, trace where this fixture is mounted/copied and whether `useradd` is invoked in pre-test steps for this case.

