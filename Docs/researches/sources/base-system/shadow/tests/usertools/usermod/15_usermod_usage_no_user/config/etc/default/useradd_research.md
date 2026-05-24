# Research: sources/base-system/shadow/tests/usertools/usermod/15_usermod_usage_no_user/config/etc/default/useradd

Source group: `group-008072-d42701f435d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/15_usermod_usage_no_user/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a `shadow` test case (`usermod/15_usermod_usage_no_user`).
- Provides deterministic non-system defaults so test behavior is isolated from host machine defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path.
- `GROUP=10`: default primary group ID when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Optional but commented examples: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by `useradd(8)` logic from the `shadow` user-management toolchain.
- In test context, depends on harness/chroot/container path mapping this file to `etc/default/useradd`.

**Integration role**
- Acts as controlled input configuration for the test scenario.
- Even though the case is under `usermod`, this file helps ensure no accidental reliance on host `/etc/default/useradd` values during execution.

**Risks / edge cases**
- Fake shell (`/bin/foobar`) and old `EXPIRE` date can cause failures if this config leaks into non-test execution.
- Ambiguity risk: if `usermod` should not read this file, test may be validating indirect effects from shared library/config parsing behavior.
- Date-based value is static; future parser or validation changes could alter expected outcomes.

**Study notes**
- Verify in source whether `usermod` reads `/etc/default/useradd` directly or only `useradd` does.
- Check this test’s assertions to see if config is expected to be ignored vs. consumed.
- Compare with neighboring fixtures to confirm which defaults are intentionally “odd” for detection of unintended config use.

