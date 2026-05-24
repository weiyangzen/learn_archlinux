# Research: sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/config/etc/default/useradd

Source group: `group-005916-e498ff7b06c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used inside the `gpasswd` test environment.
- Provides deterministic defaults for account creation tools so tests run with controlled policy values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify tooling reads config literally rather than assuming valid system shell.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: lockout delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (old date, likely deliberate fixture data).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so inactive in this fixture.

**Dependencies**
- Parsed by `useradd(8)` behavior in shadow tools.
- Depends on test harness mounting/using this file as `/etc/default/useradd` for the scenario.

**Integration role**
- Lives under a `gpasswd` test case, but config targets shared account-management defaults; it stabilizes environment assumptions for related tooling invoked during tests.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) can break account creation if a test unexpectedly performs real shell validation.
- Expiry date in 2007 can force accounts into expired state and affect unrelated assertions if reused broadly.
- Hardcoded `GROUP=10` may not match distro defaults; portability risk if test expects host-like group mapping.

**Study notes**
- Treat this as fixture data, not production guidance.
- When debugging failures, check whether account state comes from these defaults versus explicit CLI flags.
- Confirm test isolation so these values do not leak into other cases.

