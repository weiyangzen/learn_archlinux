# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/default/useradd

Source group: `group-007676-a836e1b85f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in the `shadow` test scenario `33_chpasswd-e_invalid_user`. It intentionally sets nonstandard account-creation defaults to control test behavior and surface edge cases.

### Important symbols / configuration
- `SHELL=/bin/foobar`: Deliberately unusual default shell path (likely invalid on most systems).
- `GROUP=10`: Forces a fixed primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: Redirects default home base to temporary space.
- `INACTIVE=12`: Sets account disable delay after password expiry.
- `EXPIRE=2007-12-02`: Hardcoded default account expiration date in the past.
- Commented options:
- `SKEL` remains default/unused.
- `CREATE_MAIL_SPOOL` disabled by omission.

### Dependencies
- Parsed by `useradd(8)` from shadow utilities.
- Indirectly affects downstream tools/tests invoking account creation before `chpasswd`.
- Relies on system group database containing GID `10` mapping meaningfully.

### Integration role
Part of test-local `/etc/default/useradd` overlay under a `chpasswd` PAM test case. It shapes user metadata defaults so the test can validate behavior under constrained/invalid account defaults while focusing on invalid-user handling.

### Risks / sharp edges
- Past `EXPIRE` date can make created accounts immediately expired, which may confound failures if not expected.
- Invalid shell path can cause login/shell-related side effects unrelated to `chpasswd`.
- Fixed `GROUP=10` is environment-sensitive if GID mapping differs.
- `HOME=/tmp` may create collisions or cleanup side effects across parallel tests.

### Study notes
- Distinguish `useradd` default-time effects from `chpasswd` runtime effects when triaging failures.
- Check whether the test harness mounts this file in isolation versus touching host defaults.
- If reproducing manually, confirm how `-n`, `-g`, and group creation flags interact with `GROUP=10`.

