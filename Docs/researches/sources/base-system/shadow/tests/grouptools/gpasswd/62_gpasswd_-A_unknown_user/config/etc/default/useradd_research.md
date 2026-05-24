# Research: sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/default/useradd

Source group: `group-005982-0ba28b920b38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` test case (`-A` with unknown admin user) that provides a controlled `/etc/default/useradd` configuration. It shapes default account-creation behavior during test setup so outcomes are deterministic.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for verifying defaults are read, not validated too aggressively at this stage.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is exercised.
- `HOME=/tmp`: relocates default home base to temporary path for test isolation.
- `INACTIVE=12`: sets account disable window after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date (historical/past date).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` logic from the Shadow suite.
- Indirectly affects any test helper/setup step that creates users before invoking `gpasswd`.
- Assumes test harness overlays this file into a synthetic `/etc/default/useradd` path (not host-global config).

### Integration role
Acts as baseline policy input in this test directory’s config tree. Even though the target test is `gpasswd`, group/admin membership scenarios often rely on precreated users/groups; this file ensures those prerequisite users are created with predictable defaults.

### Risks / edge cases
- `EXPIRE=2007-12-02` may force immediate-expired accounts if actually applied, potentially causing side effects unrelated to the `gpasswd -A unknown user` assertion.
- `SHELL=/bin/foobar` may break downstream login/shell-dependent steps if tests unexpectedly validate executable shells.
- `GROUP=10` assumes group ID semantics in test image; mismatch could create brittle behavior if fixture isolation is incomplete.
- If accidentally used outside sandboxed tests, could be dangerous as a system default override.

### Study notes
- In Shadow tests, config fixtures can be cross-cutting: files under a `gpasswd` test may primarily influence setup utilities (`useradd`).
- Verify in harness code whether this file is copied/chroot-mounted per test case and whether all keys are consumed in this scenario.
- When debugging failures, distinguish between `gpasswd` command semantics and prior account provisioning side effects from this default file.

