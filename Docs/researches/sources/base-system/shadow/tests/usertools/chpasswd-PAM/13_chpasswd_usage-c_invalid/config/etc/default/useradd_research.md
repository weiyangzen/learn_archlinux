# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/default/useradd

Source group: `group-007600-2e6a5f4faebd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults within a Shadow test scenario (`chpasswd-PAM`, case `13_chpasswd_usage-c_invalid`).
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to provoke/verify handling of invalid/default shell behavior.
- `GROUP=10`: fixed default group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: explicit account default expiry date (historical/past date in modern runs).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as comments (effectively unset).

**Dependencies**
- Consumed by Shadow `useradd` logic that reads `/etc/default/useradd`.
- Indirectly affects downstream test steps that rely on account metadata before/after `chpasswd`.
- Depends on test harness mounting or injecting this file at the expected path.

**Integration role**
- Acts as environment/input config for the test case, not production distro defaults.
- Helps isolate `chpasswd`/PAM behavior by pinning user creation defaults to known values, including edge-case values.

**Risks / edge cases**
- `/bin/foobar` may fail shell validation or produce account states that differ across builds/options.
- `EXPIRE=2007-12-02` is always in the past for current dates, which can force immediate expiry-related behavior and mask other failures.
- `HOME=/tmp` can introduce permission/policy differences across environments.

**Study notes**
- When debugging this test, inspect how `useradd` parses and validates this file first, then verify which defaults are actually applied to created users.
- Distinguish failures caused by PAM/`chpasswd` from failures caused by deliberately invalid/default account attributes in this fixture.

