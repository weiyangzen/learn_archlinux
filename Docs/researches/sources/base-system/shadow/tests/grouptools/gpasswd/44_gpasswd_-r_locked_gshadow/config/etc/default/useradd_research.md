# Research: sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/config/etc/default/useradd

Source group: `group-005912-1eed515f9f35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults inside a `shadow` test scenario (`gpasswd -r` with locked `gshadow` context, per path).
- Provides deterministic `/etc/default/useradd` values so account/group tool behavior is reproducible during tests.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; useful to verify tools read config literally rather than assuming `/bin/sh`/`/bin/bash`.
- `GROUP=10`: default primary group when `useradd -n` is used (per inline comment).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiration.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options document optional behavior:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Parsed by `useradd(8)`/shadow user-management tooling.
- Semantics depend on shadow’s config parser and account creation logic.
- Indirectly relevant to grouptools tests when user/group state setup depends on `useradd`.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, indicating isolated test configuration rather than system-global runtime config.
- Acts as an input baseline for creating users during the test suite, helping validate downstream group/password operations.

**Risks / edge cases**
- `EXPIRE` date is in the past; account creation may immediately produce expired accounts, which can affect unrelated assertions if not intentional.
- `SHELL=/bin/foobar` may fail in environments that validate shell existence, or intentionally trigger fallback/error paths.
- `HOME=/tmp` can cause collisions/cleanup issues if tests run concurrently without isolation.

**Study notes**
- To understand exact impact, trace where this fixture is mounted/copied into test root and which test helper invokes `useradd`.
- Check whether assertions in `44_gpasswd_-r_locked_gshadow` rely on expired/invalid-shell behavior vs merely tolerating it.

