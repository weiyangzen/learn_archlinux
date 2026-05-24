# Research: sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/config/etc/default/useradd

Source group: `group-006029-f0b151cb4a1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/config/etc/default/useradd`

**Purpose**
- Test-fixture version of `/etc/default/useradd` used under a `groupadd` test scenario (`05_groupadd_set_GID`).
- Provides deterministic `useradd` defaults inside the test rootfs/config tree.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: clearly nonstandard shell value; useful as a sentinel in tests.
- `GROUP=10`: default primary group used by `useradd` when `-n` is specified.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical value).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies / consumers**
- Parsed by `useradd(8)` (or helper logic reading `/etc/default/useradd`) in the test environment.
- Not directly a `groupadd` config file, but co-located in the grouptools test fixture set.

**Integration role**
- Acts as ambient account-creation policy data in this test case’s config tree.
- Helps ensure tool behavior is evaluated against controlled defaults rather than host system defaults.

**Risks / gotchas**
- Stale/default-expired `EXPIRE` date can cause surprising account-state outcomes if reused outside isolated tests.
- Nonexistent shell path (`/bin/foobar`) would break real login behavior if accidentally deployed.
- Ambiguity risk: readers may assume relevance to `groupadd` logic even though keys are `useradd`-oriented.

**Study notes**
- In this test family, treat files under `config/etc/default/` as fixture inputs, not production recommendations.
- When tracing failures, verify whether the test harness invokes any code path that reads `useradd` defaults indirectly.

