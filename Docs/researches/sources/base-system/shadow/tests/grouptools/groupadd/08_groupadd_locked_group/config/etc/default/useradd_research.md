# Research: sources/base-system/shadow/tests/grouptools/groupadd/08_groupadd_locked_group/config/etc/default/useradd

Source group: `group-006040-6205c0d8ff20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/08_groupadd_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a `shadow` test scenario (`groupadd` suite, locked-group case).
- Provides explicit non-default values so test behavior is deterministic and easy to detect when defaults are read/applied.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful for verifying config ingestion rather than real login behavior.
- `GROUP=10`: default primary group used with `useradd -n` semantics.
- `HOME=/tmp`: overrides default home base directory.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented reference knobs, not active in this fixture.

**Dependencies**
- Parsed by `useradd(8)` logic in `shadow` tooling.
- Depends on test harness layout that maps this file to `/etc/default/useradd` inside the test environment.
- Indirectly tied to group/user creation code paths that consult defaults.

**Integration role**
- Although located under a `groupadd` test case, this file influences account/group default handling in the same isolated test config tree.
- Helps validate interactions where group/user defaults may affect expected outcomes (especially around default group behavior and deterministic metadata).

**Risks / edge cases**
- Stale date (`EXPIRE=2007-12-02`) can cause immediate-expiry behavior if actually applied in runtime logic.
- Nonexistent shell (`/bin/foobar`) may break real account usability; safe only as test data.
- `HOME=/tmp` is high-risk for real systems (shared writable path), but acceptable as an isolated fixture.
- Potential confusion: file name suggests `useradd` defaults while test directory focuses on `groupadd`; coupling should be documented in test intent.

**Study notes**
- Track where tests mount/read this file to confirm whether all keys are exercised or only a subset.
- Verify whether locked-group test assertions depend on `GROUP=10` specifically or just on presence of defaults.
- Compare with neighboring test fixtures to identify which fields are intentionally varied per scenario.

