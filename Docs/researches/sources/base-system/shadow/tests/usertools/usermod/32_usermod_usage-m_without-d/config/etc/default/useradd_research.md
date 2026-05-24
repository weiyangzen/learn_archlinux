# Research: sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/default/useradd

Source group: `group-008140-23d8c0439d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case `32_usermod_usage-m_without-d`, providing a controlled `/etc/default/useradd` baseline. It appears designed to verify behavior when `usermod -m` is used without `-d` under non-default account creation settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell to make config effects easy to detect.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home root for newly added users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (legacy/static value for deterministic test behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so defaults from tool/system remain in effect.

### Dependencies
- Consumed by Shadow `useradd`/`usermod` tooling in test harness context.
- Relies on parser semantics of `/etc/default/useradd` format.
- Indirectly depends on group/database state (e.g., group id `10` existing or behavior when absent).

### Integration role
- Provides deterministic account-default inputs for this specific test scenario.
- Helps isolate whether `usermod` behavior is tied to `-m`/`-d` semantics rather than ambient system defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may be invalid on real systems; safe for fixture use but could fail if test unexpectedly validates executable shells.
- `EXPIRE=2007-12-02` is in the past; account creation paths that enforce expiry may behave differently across environments.
- `GROUP=10` can vary by distro/site policy, potentially causing portability issues if tests assume specific group metadata.

### Study notes
- Key question for this fixture: which fields `usermod` reads vs ignores when modifying existing users.
- Compare this with sibling test configs to see which default knobs are intentionally varied for `-m` without `-d`.
- Verify whether the test asserts file moves, home path changes, or just CLI usage/error behavior.

