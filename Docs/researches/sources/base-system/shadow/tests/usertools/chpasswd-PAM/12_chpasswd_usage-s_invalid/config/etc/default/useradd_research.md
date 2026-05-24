# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/config/etc/default/useradd

Source group: `group-007596-95718783d6c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` usertools tests, providing a controlled `/etc/default/useradd` input.
- Located under `12_chpasswd_usage-s_invalid`, so it likely supports a negative/invalid-shell usage scenario by forcing nonstandard defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard default login shell.
- `GROUP=10`: fixed default group when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: disables account 12 days after password expiration.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented guidance, so inactive in this fixture.

**Dependencies**
- Parsed by `useradd(8)` default-config logic (`/etc/default/useradd` semantics).
- Indirectly tied to the `chpasswd-PAM` test harness that stages this file into a test rootfs/config tree.
- Behavior may also depend on system/user database and PAM test environment setup outside this snippet.

**Integration role**
- Acts as deterministic config input to validate how user-management tooling handles defaults during test execution.
- The invalid-looking `SHELL` value is key for exercising error handling/usage-path behavior in this specific test case family.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, which can force immediate-expired-account behavior if interpreted literally.
- `HOME=/tmp` can cause shared-path side effects if isolation is weak.
- `GROUP=10` assumes consistent group mapping in the test environment.
- If a test unexpectedly enables commented options, results would diverge from fixture intent.

**Study notes**
- Cross-check the corresponding test script/assertions for which fields are actually consumed (`SHELL` is the likely focal point here).
- Verify whether the test expects parser acceptance, command failure, or warning text when `SHELL` is invalid.
- Compare with sibling fixtures in nearby test cases to see which variable differences are intentional signal vs baseline noise.

