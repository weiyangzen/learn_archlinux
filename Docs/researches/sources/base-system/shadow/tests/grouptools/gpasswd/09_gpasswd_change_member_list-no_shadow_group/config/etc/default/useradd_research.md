# Research: sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005780-5e67d74f98a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `gpasswd` test case `09_gpasswd_change_member_list-no_shadow_group`.  
It provides a controlled `/etc/default/useradd` with nonstandard defaults so test behavior is deterministic and can validate parsing/side effects in an environment without a shadow group file.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to make default propagation detectable.
- `GROUP=10`: fixed default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: overrides default home base path.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- Commented but relevant knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

### Dependencies
- Consumed by `useradd(8)` logic in `shadow` tools.
- Indirectly affects tests that rely on account creation defaults before/around `gpasswd` member-list operations.
- Depends on test harness mounting this file at `etc/default/useradd` in the test root.

### Integration role
- Part of per-test config tree under `tests/grouptools/gpasswd/.../config`.
- Ensures test runtime does not rely on host distro defaults (shell, home layout, expiry policy), reducing environmental flakiness.
- Supports scenario isolation for `no_shadow_group` behavior by pinning unrelated account defaults.

### Risks / gotchas
- Hardcoded `EXPIRE=2007-12-02` is intentionally “past”; if test logic unexpectedly creates users, accounts may be immediately expired.
- `SHELL=/bin/foobar` likely nonexistent; can trigger failures if code paths validate shell existence.
- `GROUP=10` is distro-dependent in meaning; safe for fixture isolation but risky if assumptions leak into broader tests.
- `HOME=/tmp` may interact with cleanup or permission assumptions.

### Study notes
- Verify whether this test actually invokes `useradd` or only needs file presence.
- Trace where `09_gpasswd_change_member_list-no_shadow_group` loads config chroot to confirm these values are asserted vs. incidental.
- Compare with neighboring `gpasswd` test fixtures to identify which keys are varied specifically for this case.

