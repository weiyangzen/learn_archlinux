# Research: sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group/config/etc/default/useradd

Source group: `group-007384-502f64a72fe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usertools` scenario `19_usermod_change_supplementary_groups-unknown_numerical_group`.  
It provides a controlled `/etc/default/useradd` so account-management commands run with deterministic defaults during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for ensuring tests don’t depend on real system shell defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: forces predictable home base path.
- `INACTIVE=12`: password-expiry inactivity disable window.
- `EXPIRE=2007-12-02`: fixed account expiration date.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow tools that read `/etc/default/useradd` (primarily `useradd`; test may indirectly validate behavior around `usermod` flows where account defaults matter).
- Depends on parser support for key-value format and date-string handling.

### Integration role
- Acts as test-local config under `config/etc/default/useradd`, likely mounted/copied into an isolated test root.
- Helps isolate this test from host distro defaults, especially around groups and account metadata, improving reproducibility for supplementary-group edge cases.

### Risks / edge considerations
- Hardcoded past `EXPIRE` date can trigger immediate-expiry behavior if the test path unintentionally exercises account validity checks.
- Invalid/nonexistent shell (`/bin/foobar`) may cause failures if any step requires executable login shell validation.
- `GROUP=10` assumes a numeric group context; mismatches in test environment group database can affect expectations.

### Study notes
- In this scenario, distinguish what is validated by `usermod` directly vs. what is inherited from `useradd` defaults.
- Track whether the test asserts behavior for unknown numeric supplementary groups independently of `GROUP=10`.
- If debugging failures, verify which keys are actually read in the specific command path (not all fields here are necessarily exercised).

