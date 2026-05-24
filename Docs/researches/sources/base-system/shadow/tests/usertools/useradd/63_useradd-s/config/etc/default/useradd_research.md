# Research: sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/default/useradd

Source group: `group-007947-19d060d7e1ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/default/useradd`

**Purpose**
Test fixture for `useradd` defaults, used in the `shadow` test suite (case `63_useradd-s`) to control baseline account-creation behavior during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: Nonstandard default shell; likely intentional to test shell-selection behavior (especially interaction with `-s`).
- `GROUP=10`: Default group used when `-n` is specified.
- `HOME=/tmp`: Default home base path.
- `INACTIVE=12`: Days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: Default account expiry date (fixed historical date for deterministic behavior).
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` logic that reads `/etc/default/useradd`.
- Consumed indirectly by the surrounding test harness that stages this file under a test-local `etc/default/useradd`.

**Integration role**
Provides deterministic defaults so test expectations are stable and independent of host distro defaults. In this specific test directory, it likely supports assertions about how `useradd -s` behaves relative to configured `SHELL`.

**Risks / edge cases**
- `/bin/foobar` may not exist; behavior depends on whether `useradd` validates shell path at creation time.
- `EXPIRE` format/date parsing can be strict; malformed handling would break tests.
- `GROUP=10` is environment-assumptive if group IDs differ, though test harness usually isolates this.
- `HOME=/tmp` can mask normal home-directory semantics.

**Study notes**
- Treat this as test data, not production policy.
- To fully confirm intent, pair with the corresponding test script/assertions in `63_useradd-s` (not provided here), especially checks around `-s` override precedence vs `SHELL` default.

