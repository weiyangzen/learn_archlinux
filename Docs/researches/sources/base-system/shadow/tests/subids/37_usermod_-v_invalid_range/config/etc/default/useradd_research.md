# Research: sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/default/useradd

Source group: `group-007124-4ac7e773c496`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/default/useradd`

**Purpose**  
Test fixture for `useradd` defaults used by the Shadow test case `37_usermod_-v_invalid_range`. It provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell path.
- `GROUP=10`: fixed primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: inactivity lockout period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate optional behaviors left disabled in this fixture.

**Dependencies**
- Parsed by Shadow `useradd(8)` implementation using `/etc/default/useradd` semantics.
- Indirectly affects any test flow that creates/modifies users before validating `usermod -v` range handling.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, so it is likely injected into an isolated test root/chroot rather than host `/etc`.
- Ensures predictable defaults independent of host distro settings (shell, group, home, expiry policy).

**Risks**
- Extremely old `EXPIRE` date can cause immediate-expired-account behavior; useful for testing but can confuse unrelated assertions if reused.
- Fake shell (`/bin/foobar`) may break login/shell-dependent checks if a test unexpectedly executes the user shell.
- `HOME=/tmp` can introduce cross-test interference if cleanup/isolation is weak.
- `GROUP=10` assumes specific group mapping in the test environment.

**Study notes**
- Treat this file as fixture data, not production guidance.
- When debugging failures in this test group, verify whether account state side effects come from these defaults vs. the `usermod -v` argument validation itself.
- Cross-check harness setup to confirm this config is mounted/copied into the intended test root before command execution.

