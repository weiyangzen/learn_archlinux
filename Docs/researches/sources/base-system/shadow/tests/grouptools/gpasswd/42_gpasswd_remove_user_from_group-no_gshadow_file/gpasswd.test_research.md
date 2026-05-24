# Research: sources/base-system/shadow/tests/grouptools/gpasswd/42_gpasswd_remove_user_from_group-no_gshadow_file/gpasswd.test

Source group: `group-005902-18a95571fb6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/42_gpasswd_remove_user_from_group-no_gshadow_file/config.txt`

**Purpose**
- Human-readable test fixture notes describing expected account/group state before running the test.
- Documents credentials and the key membership fact: `foo` is in group `users`.

**Important symbols / configuration**
- Commented password hints for test environment users (`root`, `myuser`).
- Membership statement: `user foo, in group users`.

**Dependencies**
- Indirectly consumed by test operators and likely by surrounding test setup conventions; no executable logic here.

**Integration role**
- Serves as scenario metadata for the paired `gpasswd.test`.
- Helps explain expected preconditions for removing `foo` from `users` when `/etc/gshadow` is absent.

**Risks**
- If fixture comments drift from actual seeded system state, debugging becomes misleading.
- Plaintext password hints are acceptable in isolated test data but risky if reused outside controlled test contexts.

**Study notes**
- Treat this file as documentation of intent, not an assertion source; actual verification is in `gpasswd.test` via file comparisons.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/42_gpasswd_remove_user_from_group-no_gshadow_file/gpasswd.test`

**Purpose**
- Regression/integration test verifying `gpasswd -d foo users` works correctly when `/etc/gshadow` does not exist.
- Ensures only intended group membership changes occur and unrelated auth/group files remain unchanged.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle and safety:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure.
- Core operation:
  - `rm -f /etc/gshadow`
  - `gpasswd -d foo users`
- Assertions via `compare_file.pl`:
  - `/etc/passwd` unchanged vs `config/etc/passwd`
  - `/etc/group` equals `data/group` (expected membership removal)
  - `/etc/shadow` unchanged vs `config/etc/shadow`
  - `/etc/gshadow` remains absent (`test ! -f /etc/gshadow`)

**Dependencies**
- Runtime tools: POSIX shell, `gpasswd`, `rm`, `test`.
- Project utilities: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files under `config/` and `data/`.

**Integration role**
- Part of shadow’s `grouptools/gpasswd` testsuite, covering a no-`gshadow` edge case.
- Validates behavior against full-system auth/group files, not just command exit status.

**Risks**
- Requires control over `/etc/*`; unsafe outside isolated test environments (container/chroot/VM).
- Hardcoded user/group expectations (`foo`, `users`) can break if fixture provisioning changes.
- Typo in log message (“usrs”) is harmless but reduces clarity.

**Study notes**
- Good example of invariant testing: modify one target (`/etc/group`) while asserting non-target files remain untouched.
- Trap-based restoration pattern is critical for destructive system-file tests.

