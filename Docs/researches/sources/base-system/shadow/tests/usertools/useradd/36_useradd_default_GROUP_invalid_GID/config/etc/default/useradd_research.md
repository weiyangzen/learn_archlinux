# Research: sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/default/useradd

Source group: `group-007839-1b554943bab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` behavior when default settings are loaded from `/etc/default/useradd`, specifically around `GROUP` handling in the `36_useradd_default_GROUP_invalid_GID` scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell value; likely non-functional in real systems.
- `GROUP=3000`: key field for this test; expected to exercise invalid/unresolvable default group behavior (per test name).
- `HOME=/tmp`: nonstandard default home base for test isolation.
- `INACTIVE=12`: default password inactivity lock window.
- `EXPIRE=2007-12-02`: explicit default account expiry (historical date, useful for deterministic test behavior).
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` indicate optional branches not enabled in this fixture.

**Dependencies**
- Parsed by `useradd(8)` and its config-reading path for `/etc/default/useradd`.
- Test outcome depends on system/group database state (e.g., whether GID `3000` exists) and how the test harness provisions `/etc/group`/NSS.

**Integration role**
- Provides deterministic defaults for one targeted regression/behavior test under `shadow/tests/usertools/useradd/...`.
- Works as input data, not executable logic; expected to be mounted/copied into a test rootfs/config sandbox.

**Risks / edge cases**
- If test environment accidentally defines GID `3000`, “invalid GID” intent may be neutralized.
- `EXPIRE` and fake shell values can affect unrelated assertions if the test is not tightly scoped.
- Behavior may vary with NSS backend/config if test isolation is incomplete.

**Study notes**
- Correlate this fixture with the matching test script/assertions in `36_useradd_default_GROUP_invalid_GID` to confirm what “invalid” means (nonexistent group vs syntactic invalidity).
- Check whether test invokes `useradd -n`/`-g`, since comments indicate `GROUP` default is relevant in specific option paths.


