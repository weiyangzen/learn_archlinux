# Research: sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/default/useradd

Source group: `group-005868-23b6aff18c6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/33_gpasswd_add_user_to_group-no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults, scoped to this `gpasswd` test scenario (`no_gshadow_file`).
- Provides deterministic account-creation defaults so group-tool behavior can be tested under controlled user metadata.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` left unset.

**Dependencies**
- Consumed by Shadow’s `useradd` logic via `/etc/default/useradd` format.
- Effective behavior depends on how test scripts invoke `useradd` flags (`-n`, `-g`, home creation, etc.).

**Integration role**
- Supports a `gpasswd` test by shaping how any test-created users are initialized, especially default group/home/shell/expiry properties.
- In a `no_gshadow_file` case, helps isolate group-management behavior from unrelated system defaults.

**Risks / caveats**
- `EXPIRE=2007-12-02` can create immediately expired accounts in real-time runs; likely intentional but brittle if reused outside this fixture.
- `SHELL=/bin/foobar` may break login/shell-dependent steps if tests assume executable shell.
- `GROUP=10` assumes that GID exists and maps consistently in the test environment.

**Study notes**
- Key check when reading related test scripts: whether they rely on `useradd` defaults vs explicit flags.
- If failures appear user-state-related, inspect this file first for expiry/shell/group side effects.

