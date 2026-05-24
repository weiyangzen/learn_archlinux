# Research: sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/config/etc/default/useradd

Source group: `group-007883-af35d3d687e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow`’s `useradd` behavior, specifically in test case `47_useradd-G_UID_name_duplicate`.
- Provides controlled defaults so the test can verify `useradd` logic without relying on host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: Forces a nonstandard default shell to validate default-shell handling in account creation.
- `GROUP=10`: Sets default group ID used when `-n` is specified.
- `HOME=/tmp`: Default home base directory for new users.
- `INACTIVE=12`: Account disable window after password expiration.
- `EXPIRE=2007-12-02`: Fixed default account expiration date (intentionally deterministic, though old).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving those behaviors unset/default in this fixture.

**Dependencies**
- Consumed by `useradd(8)` test execution via `/etc/default/useradd` lookup semantics.
- Indirect dependency on shadow test harness setup that mounts/copies this file into a test rootfs/config tree.

**Integration role**
- Anchors deterministic baseline inputs for the duplicate UID/name scenario test.
- Helps isolate whether failures come from UID/name/group logic versus environmental drift in defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` likely does not exist; safe for metadata tests, but could break tests that require executable login shell validation.
- `EXPIRE=2007-12-02` is in the past; can trigger immediate-expiry semantics if the test unexpectedly checks account usability.
- `GROUP=10` assumes test environment has expected group mapping/behavior for that GID.
- `HOME=/tmp` may interact with cleanup/collision if multiple test users are created.

**Study notes**
- In this test family, treat this file as a fixture override, not production guidance.
- When diagnosing failures, first confirm which `useradd` options the case passes (`-n`, `-g`, etc.), since defaults here only apply when options are omitted or specific flags trigger them.

