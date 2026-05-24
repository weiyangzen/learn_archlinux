# Research: sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/default/useradd

Source group: `group-007048-8902162dd42f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow`’s `useradd` behavior, providing a non-default `/etc/default/useradd` config.
- Used to force deterministic defaults in a subids-related test (`18_useradd_min=max`) and validate how `useradd` consumes policy values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell to verify config ingestion rather than system defaults.
- `GROUP=10`: default primary group only when `useradd -n` is used; comments clarify normal behavior is per-user private group.
- `HOME=/tmp`: default parent home directory for new accounts.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior not enabled in this fixture.

**Dependencies**
- Parsed by `useradd(8)` from the `shadow` suite.
- Semantics depend on command-line flags (`-n`, `-g`) and underlying account/group handling in test environment.
- Date parsing depends on `useradd`/libshadow date format support (`YYYY-MM-DD`).

**Integration role**
- Acts as test input under `tests/subids/.../config/etc/default/`, likely overlaid into an isolated test root.
- Ensures test runs are not influenced by host `/etc/default/useradd`.
- Supports assertions around default account fields when creating users in this scenario.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be nonexistent; acceptable for config-read tests but risky if test expects executable shell validation.
- `EXPIRE=2007-12-02` is far in the past; can cause immediate-expired accounts and side effects in account-creation assertions.
- `GROUP=10` assumes that GID exists in the test NSS/group database; missing group can fail user creation paths.
- `HOME=/tmp` may interact with permission/cleanup behavior in shared test tmp spaces.

**Study notes**
- This file is policy-focused, not executable logic; behavior is defined by how `useradd` prioritizes defaults vs CLI args.
- For deeper analysis, correlate with the specific test script/assertions in `18_useradd_min=max` to see which fields are actually asserted.
- Pay attention to whether the test targets subid allocation directly or uses this config only as environmental scaffolding.

