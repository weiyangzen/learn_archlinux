# Research: sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/default/useradd

Source group: `group-008019-765e30a3f88a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a Shadow test scenario (`usermod/01_usermod-p_no_shadow_file`).
- Provides deterministic default account-creation values so behavior under this test setup is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify defaults are taken from config rather than system assumptions.
- `GROUP=10`: default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base directory override.
- `INACTIVE=12`: inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional defaults not active in this fixture.

**Dependencies**
- Consumed by Shadow tooling that reads `/etc/default/useradd` (primarily `useradd` semantics).
- Coupled to the test harness directory layout that injects this file as config in an isolated environment.

**Integration role**
- Acts as baseline config state for the test case; ensures account defaults are controlled even if host defaults differ.
- Even though the case target is `usermod -p`, this file helps lock surrounding account metadata behavior in the same test environment.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) can cause failures outside controlled tests; should never leak into real system config.
- `EXPIRE` set to an old date can force immediate expiry behavior if interpreted literally.
- `GROUP=10` and `HOME=/tmp` are distro/environment-sensitive assumptions; fragile if test expectations are not isolated.
- Commented keys (`SKEL`, `CREATE_MAIL_SPOOL`) mean those defaults depend on tool built-ins, not this file.

**Study notes**
- Compare this fixture with sibling test configs to see which defaults are intentionally varied per scenario.
- Verify in source/tests whether `usermod` path under test reads these defaults directly or only indirectly via pre-created users.
- Check parser expectations for date format (`YYYY-MM-DD`) and handling of invalid shell paths.

