# Research: sources/base-system/shadow/tests/grouptools/groupmod/05_groupmod_change_gid_-o_override_used_GID/config/etc/default/useradd

Source group: `group-006179-90d74113edc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/05_groupmod_change_gid_-o_override_used_GID/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `groupmod` test scenario (`-o` override of an already-used GID). It provides deterministic account-default settings so test behavior is reproducible and not affected by host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell to verify config loading from fixture, not system defaults.
- `GROUP=10`: default primary group ID when user creation uses `-n` behavior path noted in comments.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default expiry date.
- Commented options:
- `SKEL` (skeleton dir) and `CREATE_MAIL_SPOOL` are intentionally not active.

### Dependencies
- Consumed by shadow user/group tooling (`useradd` defaults parser).
- Indirectly relevant to `groupmod` tests when the test setup creates users/groups or validates account/group state under controlled defaults.
- Assumes test harness mounts/points tools at this fixture path rather than real `/etc/default/useradd`.

### Integration role
- Acts as baseline environment data for this specific test case directory.
- Helps isolate the `groupmod -o` GID-collision override behavior from unrelated machine-specific policy.
- Keeps the test self-contained by pinning defaults in repo.

### Risks / edge cases
- Hardcoded legacy values (`EXPIRE=2007-12-02`, `SHELL=/bin/foobar`) can break tests if setup unexpectedly tries to execute/login with shell or enforce real-date policy.
- If parser behavior changes (date format, unknown shell handling), this fixture may start failing for reasons unrelated to `groupmod -o`.
- `GROUP=10` may interact with assumptions about reserved/system groups if tests leak outside isolated environment.

### Study notes
- In this test family, treat `useradd` defaults as environmental control, not the primary subject.
- When debugging failures in `groupmod` cases, verify whether failure originates from this defaults fixture load path before blaming GID override logic.
- Check neighboring files in same test case (`passwd/group` fixtures, scripts) to map exactly which fields are exercised vs. inert.

