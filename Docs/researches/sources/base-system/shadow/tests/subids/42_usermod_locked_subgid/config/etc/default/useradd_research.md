# Research: sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/default/useradd

Source group: `group-007144-caff6fe7ad68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a Shadow test scenario (`subids/42_usermod_locked_subgid`).
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify config parsing/propagation rather than real login usability.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical date, useful for predictable expiry-related behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting available knobs but inactive here.

**Dependencies**
- Consumed by Shadow `useradd` logic in test runtime.
- Depends on test harness mounting/reading this file as `/etc/default/useradd` equivalent within the fixture environment.

**Integration role**
- Part of test config tree under `config/etc/default/`; integrates with other fixture files to emulate a target system policy.
- Supports broader subid/usermod test by stabilizing user creation defaults that could otherwise vary by host distro.

**Risks / edge cases**
- Values are intentionally unrealistic (`/bin/foobar`, expired date); unsafe if accidentally reused outside isolated tests.
- Host contamination risk if fixture path is misapplied to real `/etc/default/useradd`.
- Date-sensitive assertions can become misleading if test intent is not explicit (expired-by-default accounts).

**Study notes**
- Treat this file as policy input, not production guidance.
- For debugging failures, verify whether the test expects `useradd -D` defaults vs explicit flags overriding these values.
- Cross-check nearby fixture files in the same test directory to see which fields are actually asserted.

