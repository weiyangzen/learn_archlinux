# Research: sources/base-system/shadow/tests/failures/groupmod/07_groupmod_passwd_open_failure/config/etc/default/useradd

Source group: `group-005314-6399f6a85979`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupmod/07_groupmod_passwd_open_failure/config/etc/default/useradd`

**Purpose**
- Static test fixture for `useradd` defaults inside a `groupmod` failure testcase (`passwd_open_failure`).
- Provides deterministic account-creation defaults so test behavior is controlled and not influenced by host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for detecting whether defaults are read/propagated rather than relying on real system shells.
- `GROUP=10`: fixed default primary group when `-n` behavior applies.
- `HOME=/tmp`: fixed home base path for test-created users.
- `INACTIVE=12`: password-expiry inactivity window.
- `EXPIRE=2007-12-02`: explicit absolute expiry date (old date, good for deterministic expiry-path behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out, so defaults for those remain tool-internal.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` config parser.
- Indirectly relevant to the `groupmod` failure test because account/group state setup in test harness may invoke `useradd` semantics.

**Integration role**
- Lives under per-test `config/etc/default/`, indicating this file is mounted/copied into an isolated test environment for this scenario.
- Helps isolate regression testing from distro-specific defaults.

**Risks**
- If test isolation fails, values like `HOME=/tmp` or fake shell path could affect real-system operations.
- Hardcoded historical `EXPIRE` date may create brittle assumptions if test expectations are not explicit about “already expired” behavior.
- `GROUP=10` can mismatch environments where GID 10 maps differently, if not fully sandboxed.

**Study notes**
- Verify in the corresponding test script/assertions whether this fixture is actually consumed (direct `useradd` call vs inherited setup).
- When triaging failures, check parser handling of invalid shell path and old `EXPIRE` date first, since both are intentional edge-like values.

