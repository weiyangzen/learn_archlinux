# Research: sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/default/useradd

Source group: `group-005590-74774be3ee34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a Shadow `usermod` failure scenario.
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to avoid host-default leakage.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical/past value).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so defaults are not explicitly set here.

**Dependencies**
- Consumed by Shadow tools (`useradd`, indirectly relevant to `usermod` test setup).
- Depends on parser/semantics of `/etc/default/useradd` in the Shadow codebase and test harness filesystem layout.

**Integration role**
- Lives under a specific failure test case (`usermod_change_uid_passwd_rename_failure`), so it likely shapes preconditions for users/accounts involved in that failure path.
- Works with adjacent fixture files in the same test directory to emulate a controlled `/etc` environment.

**Risks / edge concerns**
- Past `EXPIRE` date can force immediate expiry behavior and may mask unrelated issues if not intentional.
- Invalid-looking shell (`/bin/foobar`) may trigger additional failures if the test unexpectedly validates shell existence.
- `GROUP=10` is distro-sensitive if assumptions about GID mapping leak into assertions.

**Study notes**
- Confirm whether this test expects account-creation side effects or only account metadata state.
- Cross-check sibling fixture files (`passwd`, `shadow`, `group`, etc.) to see how these defaults are exercised in the rename/UID-change failure path.
- Verify whether the harness mounts this as `/etc/default/useradd` exactly or merges with other defaults.

