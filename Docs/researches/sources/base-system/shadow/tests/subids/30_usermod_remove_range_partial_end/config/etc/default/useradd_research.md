# Research: sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/default/useradd

Source group: `group-007096-bad0427b989a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `subids` test scenario (`30_usermod_remove_range_partial_end`), providing a controlled `/etc/default/useradd` file.
- Establishes deterministic defaults for account creation behavior during test setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value, likely to make config effects obvious in tests.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- Commented options:
  - `SKEL=/etc/skel` (disabled)
  - `CREATE_MAIL_SPOOL=yes` (disabled)

**Dependencies**
- Parsed by Shadow `useradd(8)` default-config handling (`/etc/default/useradd` format).
- Depends on test harness mounting/copying this file into the test root (`config/etc/default/useradd` layout indicates fixture injection).
- Semantic dependency on system/group IDs existing in the test environment (e.g., group `10`) if exercised.

**Integration role**
- Supports reproducible user/account creation defaults in this test case; likely upstream setup for a `usermod`/subid-range behavior check.
- Acts as environmental baseline rather than executable logic.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be invalid on real systems; safe in tests if shell executability is not required.
- `EXPIRE` is in the past; can force immediate-expiry behavior if account lifecycle logic is touched.
- `GROUP=10` can fail or diverge if group mapping differs in test root.
- Commented-out `SKEL`/mail spool options mean tests may not cover those branches.

**Study notes**
- Verify in adjacent test scripts whether user creation occurs before the subid mutation step and which defaults are actually consumed.
- Compare with sibling `tests/subids/*/config/etc/default/useradd` fixtures to identify which fields are varied per scenario.
- Trace parser behavior for date and inactive fields to confirm whether they are relevant or inert in this specific test path.

