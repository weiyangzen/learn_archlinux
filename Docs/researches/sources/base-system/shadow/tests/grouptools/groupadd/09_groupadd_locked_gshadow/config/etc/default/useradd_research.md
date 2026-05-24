# Research: sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/default/useradd

Source group: `group-006044-095e8ac763b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a `shadow` grouptools test case (`groupadd/09_groupadd_locked_gshadow`).
- Provides explicit non-default `useradd(8)` defaults so test behavior is deterministic and not tied to host system config.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new users (intentionally unusual value in a test context).
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented examples (not active).

**Dependencies**
- Parsed by `useradd` behavior that reads `/etc/default/useradd`.
- Semantics depend on shadow’s user/group account tooling and test harness file-layout injection under `config/etc/default/`.

**Integration role**
- Acts as controlled input data in the test environment.
- Ensures the test run does not rely on real `/etc/default/useradd` from the executing machine.
- Even in a `groupadd` test path, this file can stabilize shared account-management defaults in a broader toolchain setup.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, which can force immediate-expiry behavior if exercised.
- `SHELL=/bin/foobar` may be non-existent; useful for robustness testing but risky if accidentally used outside isolated tests.
- `GROUP=10` assumes meaning of GID 10 in test DB; portability depends on fully mocked passwd/group state.

**Study notes**
- Treat this as fixture data, not production guidance.
- When reading related test logic, check whether the case actually invokes `useradd` paths or just keeps this file for environment completeness.
- Verify in neighboring test scripts which keys are asserted vs. merely present.

