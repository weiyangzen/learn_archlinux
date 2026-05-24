# Research: sources/base-system/shadow/tests/failures/groupdel/04_groupdel_group_open_failure/config/etc/default/useradd

Source group: `group-005286-3ac245733096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupdel/04_groupdel_group_open_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a failure-test sandbox (`groupdel_group_open_failure`).
- Provides deterministic account-creation defaults if test setup invokes `useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group when `useradd -n` behavior uses configured group.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving tool defaults for those behaviors.

**Dependencies**
- Parsed by Shadow’s `useradd` configuration reader for `/etc/default/useradd`.
- Effective only when test harness points commands at this fixture tree (isolated root/config layout).
- Indirect dependency on how setup scripts create users/groups before running `groupdel` failure checks.

**Integration role**
- Supports reproducible preconditions in the test environment by overriding host defaults.
- Although the target scenario is `groupdel` failure, this file likely stabilizes user/group setup steps used by the same test case.

**Risks / edge effects**
- Invalid shell (`/bin/foobar`) can trigger validation/runtime differences if `useradd` enforces shell existence.
- `EXPIRE=2007-12-02` can create immediately expired accounts, potentially affecting unrelated assertions.
- `HOME=/tmp` may cause shared-path side effects in tests if cleanup is incomplete.

**Study notes**
- Confirm whether this specific test actually invokes `useradd` (or only ships generic fixture config).
- Trace parser behavior for invalid shell path in this Shadow version.
- Check if expired-default accounts can leak into `groupdel` failure causality and create false positives.

