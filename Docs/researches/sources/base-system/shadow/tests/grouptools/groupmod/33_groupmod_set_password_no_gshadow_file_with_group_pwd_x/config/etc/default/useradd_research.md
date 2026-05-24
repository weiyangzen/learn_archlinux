# Research: sources/base-system/shadow/tests/grouptools/groupmod/33_groupmod_set_password_no_gshadow_file_with_group_pwd_x/config/etc/default/useradd

Source group: `group-006283-ce01235fb189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/33_groupmod_set_password_no_gshadow_file_with_group_pwd_x/config/etc/default/useradd`

**Purpose**
- Static test fixture for `useradd(8)` defaults inside a `shadow` test scenario.
- Provides deterministic account-creation defaults during the `groupmod` test setup (`33_groupmod_set_password_no_gshadow_file_with_group_pwd_x`).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate supported knobs but disabled in this fixture:
  - `SKEL`
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Parsed by `useradd` logic from the `shadow` suite (`/etc/default/useradd` format).
- Indirectly depends on test harness mounting/copying this file into test rootfs/config tree.

**Integration role**
- Acts as environment control for tests that may create/modify users/groups before asserting `groupmod` behavior.
- In this case, likely supports reproducibility when testing group password handling without `gshadow` (inferred from path name).

**Risks / fragility**
- `EXPIRE=2007-12-02` is historically expired; can trigger edge behavior if date handling is strict.
- `SHELL=/bin/foobar` may be nonexistent; safe for config parsing tests but risky if execution/path validation is involved.
- `GROUP=10` and `HOME=/tmp` assume test-isolated namespace; could conflict if accidentally run against host-like state.

**Study notes**
- Compare with sibling test fixtures to see which fields are intentionally varied for this case.
- Check test scripts/assertions for whether `useradd` is actually invoked and which defaults are consumed.
- If debugging failures, verify whether parser accepts commented/omitted keys exactly as expected.

