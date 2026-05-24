# Research: sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/default/useradd

Source group: `group-006084-f360e1d89c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` grouptools test scenario. It provides controlled defaults so test behavior is deterministic and not influenced by host machine settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect whether code reads/propagates this value.
- `GROUP=10`: default primary group ID for `useradd` when certain flags are used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by `useradd`-related config parsing in `shadow` tooling.
- Indirect dependency on test harness that mounts/overrides `config/etc/default/useradd` for this case.
- Date parsing depends on `YYYY-MM-DD` format support in shadow/user management code.

### Integration role in this test area
- Lives under a `groupadd` test case, suggesting shared environment setup across group/user tools.
- Likely ensures group-related tests run with known account-default parameters, preventing ambient `/etc/default/useradd` differences from affecting results.

### Risks / gotchas
- Nonexistent shell (`/bin/foobar`) can break tests if user creation/login shell validation unexpectedly occurs.
- Hardcoded old expiry date (`2007-12-02`) may trigger immediate-expired-account behavior if account defaults are actually applied.
- If test unexpectedly executes real system tools outside isolation, values like `HOME=/tmp` and `GROUP=10` could cause side effects.

### Study notes
- Distinguish what `groupadd` itself reads vs. what is merely present in shared fixture config.
- Cross-check with companion test inputs (`login.defs`, expected outputs) to confirm whether this file is active in assertions or only environmental ballast.
- For debugging failures, first verify the harness is redirecting config lookup to this fixture path rather than host `/etc/default/useradd`.

