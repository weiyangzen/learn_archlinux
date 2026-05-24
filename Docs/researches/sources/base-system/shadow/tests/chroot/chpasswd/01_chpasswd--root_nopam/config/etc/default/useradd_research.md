# Research: sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/default/useradd

Source group: `group-004669-a1d2ea3b6677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` inside a chrooted `shadow` test case (`chpasswd/01_chpasswd--root_nopam`).  
It defines deterministic non-default account-creation settings so test behavior is controlled and reproducible.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`
  - Sets default login shell to a clearly nonstandard value.
- `GROUP=10`
  - Default group used when `useradd -n` behavior applies.
- `HOME=/tmp`
  - Default base home directory.
- `INACTIVE=12`
  - Days after password expiry before disabling account.
- `EXPIRE=2007-12-02`
  - Default account expiry date (fixed historical date).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` behavior in the test environment.
- Indirectly relevant to any test setup steps that create users before/around `chpasswd`.
- Relies on chroot config layout matching `/etc/default/useradd`.

### Integration Role
- Acts as injected policy in the chroot test root.
- Ensures user creation defaults are test-controlled rather than host/system defaults.
- Helps isolate `shadow` test logic from distro-specific `/etc/default/useradd` values.

### Risks / Edge Cases
- `SHELL=/bin/foobar` may intentionally point to a nonexistent shell; useful for testing but risky if assumptions differ.
- `EXPIRE=2007-12-02` is always in the past, which can force immediate expiry-related states.
- `GROUP=10` is distro-dependent semantically; numeric stability is better than name-based, but meaning may differ across environments.
- If `useradd` isn’t invoked in this test path, some settings may be inert and create false confidence about coverage.

### Study Notes
- Verify where this fixture is mounted/copied into chroot and which test steps call `useradd`.
- Check whether assertions in this test depend on expired-account semantics (`EXPIRE`, `INACTIVE`).
- Compare with sibling test fixtures to identify which defaults are varied per scenario vs shared baseline.

