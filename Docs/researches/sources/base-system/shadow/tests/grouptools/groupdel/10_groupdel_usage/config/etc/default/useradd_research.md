# Research: sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/default/useradd

Source group: `group-006155-71fba4d92346`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` grouptools test case `groupdel/10_groupdel_usage`.
- Provides a controlled `/etc/default/useradd` so tests can validate behavior against non-default account-creation settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config parsing/propagation rather than real login usability.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base path for new users in this test context.
- `INACTIVE=12`: grace period (days) after password expiry before disabling account.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/static value).
- Commented options indicate supported knobs but disabled in this fixture:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Consumed by `useradd(8)` logic in shadow utilities during tests.
- Depends on test harness placing this file at the expected `etc/default/useradd` path in the test root.
- Indirect coupling to group/account tools (`useradd`, possibly `groupdel` test setup/teardown flows).

**Integration role**
- Part of a scenario-specific config tree under `tests/.../config/etc/default/`.
- Likely used to make `groupdel` usage tests deterministic when user/group creation side effects are involved.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail if any step requires executable shell existence (good for negative/robustness checks, risky if unintended).
- `EXPIRE=2007-12-02` is always in the past relative to modern runs; can trigger immediate-expiry behavior if interpreted literally.
- `HOME=/tmp` can create cross-test interference if cleanup/isolation is weak.

**Study notes**
- This file is configuration-only; semantics come from `useradd` parsing and test harness mount/chroot behavior.
- To deepen analysis, pair with the corresponding test script/assertions in `groupdel/10_groupdel_usage` to confirm which fields are actually asserted vs. incidental.

