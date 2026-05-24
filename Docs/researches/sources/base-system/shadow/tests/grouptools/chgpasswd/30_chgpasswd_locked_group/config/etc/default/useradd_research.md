# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/default/useradd

Source group: `group-005736-125c2bb48609`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used within the `chgpasswd` locked-group test scenario.  
It intentionally defines explicit/nonstandard defaults so test behavior is deterministic and can reveal unintended coupling to `useradd` global defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; useful as a sentinel value in tests.
- `GROUP=10`: default primary group ID when `-n` behavior applies.
- `HOME=/tmp`: default parent for home directories.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/past date).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by shadow tooling that reads `/etc/default/useradd` semantics (primarily `useradd` and related account-management paths in tests).
- Depends on parser compatibility with classic `KEY=value` format and comment handling.

### Integration role
- Lives under a specific test case config tree, so it likely gets staged into an isolated test rootfs/chroot-like environment.
- Supports repository test isolation by preventing host `/etc/default/useradd` values from affecting expected outcomes.

### Risks
- `EXPIRE=2007-12-02` and invalid-looking shell path can cause failures if a test unexpectedly creates real accounts rather than only exercising group/password paths.
- `GROUP=10` is distro-sensitive; assumptions about GID meaning may not hold outside controlled test fixtures.
- If test harness accidentally uses host config instead of this file, results become nondeterministic.

### Study notes
- Verify in this test suite where this config is mounted/copied and which commands actually consume it.
- Check whether assertions in `30_chgpasswd_locked_group` rely on these defaults directly or only use them as guardrails against accidental account creation side effects.
- Confirm whether any modern shadow code paths ignore some keys here (e.g., mail spool/skeleton behavior) in this test scope.

