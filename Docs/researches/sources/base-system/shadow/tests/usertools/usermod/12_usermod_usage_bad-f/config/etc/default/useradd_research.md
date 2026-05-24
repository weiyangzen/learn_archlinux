# Research: sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/default/useradd

Source group: `group-008059-d18b86a98e00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` test case `12_usermod_usage_bad-f`.
- Provides a controlled `/etc/default/useradd` so the test runs against known defaults instead of host system settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to validate parsing/behavior under unusual defaults.
- `GROUP=10`: default primary group when specific flags are used (`-n` behavior noted in comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: default post-password-expiry inactivity disable window.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/static test value).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options.

**Dependencies**
- Consumed by Shadow user-management tooling (`useradd` defaults file semantics), and indirectly by `usermod` tests that rely on shared account-default parsing behavior.
- Depends on test harness mounting/redirecting this file as `/etc/default/useradd` within the test environment.

**Integration role**
- Acts as deterministic config input in the `usermod` usage/error-path suite.
- Helps ensure regressions are caught when argument handling interacts with default-account policy values.

**Risks / edge cases**
- Date format and values are legacy; behavior may differ if parser rules change.
- Nonexistent shell (`/bin/foobar`) can cause failures unrelated to the specific `-f` usage path if test isolation is weak.
- Group ID and home path assumptions (`10`, `/tmp`) may be unsafe outside isolated test environments.

**Study notes**
- In this file, `INACTIVE` is the most likely tie-in to `-f` semantics (inactive days), but the exact assertion logic is not visible here.
- Comments are useful because they document expected CLI/default interactions (`-n`, group creation behavior), which can guide reading of companion test scripts.

