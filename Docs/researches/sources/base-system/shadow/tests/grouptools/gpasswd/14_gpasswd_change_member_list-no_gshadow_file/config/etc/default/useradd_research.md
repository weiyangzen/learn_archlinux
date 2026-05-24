# Research: sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005800-ed24b63e1490`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` test scenario (`gpasswd` suite, case: change member list when `gshadow` is absent).  
It provides explicit default-account settings so account/tool behavior is predictable during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful as a detectable sentinel in tests.
- `GROUP=10`: fixed default group ID/value for `useradd -n` behavior paths.
- `HOME=/tmp`: forces default home base to a controlled location.
- `INACTIVE=12`: default inactive-days-after-password-expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical, deterministic).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` logic in shadow utilities.
- Indirectly affects tests invoking account/group tooling in this fixture environment.
- Semantics depend on parser/behavior of `/etc/default/useradd` in the tested shadow version.

### Integration role
- Lives under test-local `config/etc/default/useradd`, so it is part of an isolated test root/config overlay rather than host system config.
- Supports reproducible behavior in `gpasswd`-related tests by pinning account defaults that could otherwise vary by distro/system.

### Risks / edge cases
- Nonexistent shell path (`/bin/foobar`) can break flows that validate shell executability if such validation is exercised.
- Historical `EXPIRE` date may force immediate-expired-account behavior; useful for tests but risky if reused outside fixture context.
- `GROUP=10` is distro-dependent in meaning; relying on numeric group semantics can create portability surprises.
- If fixture leaks into non-test environment, defaults are unsafe/unrealistic.

### Study notes
- In this file alone, there is no direct `gpasswd` optioning; it likely shapes surrounding user/account setup state for the scenario.
- Review sibling files in the same test case (passwd/group/gshadow fixtures and test script) to confirm which fields are actually asserted vs. just baseline defaults.

