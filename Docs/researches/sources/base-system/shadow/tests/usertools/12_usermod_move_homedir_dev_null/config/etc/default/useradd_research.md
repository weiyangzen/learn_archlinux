# Research: sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/default/useradd

Source group: `group-007356-d2182e2b54b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/default/useradd`

**Purpose**
This is a test fixture for Shadow’s `useradd` defaults inside the `12_usermod_move_homedir_dev_null` scenario. It provides deterministic account-creation defaults so later `usermod` behavior can be tested against known initial state.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify tools preserve/read configured defaults rather than assuming `/bin/sh`.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so fixture relies on tool defaults for those behaviors.

**Dependencies**
- Parsed by Shadow `useradd(8)` (and indirectly relevant to `usermod` tests that operate on users created under these defaults).
- Depends on test environment honoring this file as `/etc/default/useradd` within the test root/config tree.

**Integration role**
- Establishes baseline user metadata before running the `usermod move_homedir` test path.
- Constrains side effects so the test can isolate home-directory move semantics (especially with unusual targets like `/dev/null` in this test family).

**Risks / edge considerations**
- Hardcoded legacy date (`2007-12-02`) can create immediately expired accounts, which may affect unrelated assertions if expiry state is not expected.
- Nonexistent shell (`/bin/foobar`) can break login/shell-dependent steps if tests accidentally require real shells.
- `HOME=/tmp` may interact with host/container permissions and cleanup assumptions.

**Study notes**
- When reading nearby test logic, check whether users are created with `-n`, `-m`, or explicit `-d`; those flags determine how much of this file is actually exercised.
- Verify whether assertions target `/etc/passwd` fields only or also filesystem moves, since `HOME` and `SKEL` behavior differ by flags.

