# Research: sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/default/useradd

Source group: `group-006159-342a423c29cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/config/etc/default/useradd`

### Purpose
Test-fixture `useradd` defaults file used inside a `shadow` test case (`groupdel/11_groupdel_invalid_option`). It provides deterministic account-creation defaults for the test environment, not production system policy.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date (historical date).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd(8)` behavior in the shadow suite.
- Indirectly affects tests that create users or depend on resulting passwd/group/account fields.
- Located under test config tree, so likely injected into isolated test root/chroot rather than host `/etc/default/useradd`.

### Integration role
- Establishes controlled defaults so test outcomes are reproducible.
- In this `groupdel` test family, it likely supports setup/side effects around user/group state while the primary assertion targets invalid `groupdel` options.

### Risks
- Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date, `/tmp` home); if this file leaks into non-isolated execution, behavior can become misleading or broken.
- Cross-test coupling risk if other tests assume standard defaults.
- Date-sensitive logic may behave differently if code interprets expired defaults strictly.

### Study notes
- Treat as fixture data, not documentation of recommended defaults.
- When analyzing failures, verify whether `useradd` in that test reads this file from the test root.
- Check neighboring test assets/scripts in the same case to confirm which fields are actually asserted vs merely present for environment completeness.

