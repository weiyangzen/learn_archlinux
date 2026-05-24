# Research: sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/default/useradd

Source group: `group-006104-210f78716ea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/24_groupadd_2_groups/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a `shadow` test scenario (`grouptools/groupadd/...`).
- Provides deterministic account-creation defaults in the test config root, not a production host config.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value (likely intentional to make default-shell behavior observable in tests).
- `GROUP=10`: default primary group when `-n` is used (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented optionals:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Consumed by shadow account-management tools that read `/etc/default/useradd` (primarily `useradd` behavior).
- Semantics depend on shadow’s parser for key-value defaults and on test harness mounting this file at expected path.

**Integration role**
- Lives under a `groupadd` test case config tree, so it is part of the case’s synthetic `/etc` state.
- Helps ensure the test runs with known defaults if account-creation paths are exercised indirectly in the scenario.

**Risks / edge cases**
- Very old fixed `EXPIRE` date can force immediate-expired accounts if used directly; fine for tests, dangerous if copied to real systems.
- Invalid/default-unavailable shell path (`/bin/foobar`) may cause login/usability failures outside controlled tests.
- `HOME=/tmp` is unsafe for real-user defaults due to shared/volatile semantics.

**Study notes**
- Distinguish fixture intent vs. distro defaults: these values look intentionally “odd” for coverage.
- For deeper understanding, inspect the matching test script/assertions in `24_groupadd_2_groups` to see which keys are actually asserted vs. inert context.

