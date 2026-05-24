# Research: sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/default/useradd

Source group: `group-006013-3e75a620ad5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `groupadd` test case tree, providing a synthetic `/etc/default/useradd` configuration. It seeds deterministic defaults so tests can validate behavior when account/group tools read site defaults.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell to verify config parsing/propagation rather than real shell validity.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace period (days) after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow account-management utilities (primarily `useradd`; potentially shared parser paths used by related tools/tests).
- Depends on test harness mounting/pointing utilities to this fixture path instead of host `/etc/default/useradd`.

### Integration Role
- Lives under `tests/grouptools/groupadd/.../config`, so it is part of an isolated test environment for `groupadd`-related scenarios.
- Even though named for `useradd`, it supports cross-tool default-file behavior and ensures reproducible defaults in integration-style tests.

### Risks / Edge Cases
- Stale date (`2007-12-02`) may trigger immediate-expiry semantics depending on test logic/time handling.
- Fake shell path (`/bin/foobar`) can break tests if execution/validation is stricter than expected.
- `GROUP=10` and `HOME=/tmp` may conflict with assumptions if tests unintentionally rely on host-like defaults.
- Commented options mean behavior for `SKEL`/mail spool is implicit; tests must not assume they are active.

### Study Notes
- Verify which binaries in this test path actually parse `/etc/default/useradd` and under what flags (`-n`, `-g`, etc.).
- Check whether tests assert raw parsing, effective runtime defaults, or side effects (home dir/group/mail spool creation).
- Confirm whether test harness freezes time or compares dates literally, since `EXPIRE` is time-sensitive.

