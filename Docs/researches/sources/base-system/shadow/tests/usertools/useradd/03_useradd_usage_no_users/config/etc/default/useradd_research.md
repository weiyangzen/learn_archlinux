# Research: sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/default/useradd

Source group: `group-007707-acfbe856a371`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in a specific shadow test case (`03_useradd_usage_no_users`).
- Provides deterministic non-standard defaults so the test can verify `useradd` behavior/usage output when no existing users are present.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell to make default resolution visible in test outcomes.
- `GROUP=10`: default group used when `-n` is specified (per comments); contrasts with default per-user group creation when `-n`/`-g` are omitted.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical value for reproducibility).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by shadow `useradd` test harness via fixture path emulating `/etc/default/useradd`.
- Semantics depend on `useradd` option parsing and shadow default-handling logic.

**Integration Role**
- Part of isolated test configuration under `tests/usertools/useradd/.../config`.
- Likely mounted/copied into test rootfs/chroot so `useradd` reads these defaults instead of host settings, ensuring repeatable assertions.

**Risks / Edge Cases**
- Invalid shell path (`/bin/foobar`) may fail account creation in stricter environments; probably intentional but fragile if validation rules change.
- Hardcoded old `EXPIRE` date can trigger immediate-expiry behavior; useful for tests but sensitive to code-path changes.
- `GROUP=10` assumes meaning of GID 10 in test environment; behavior may differ if group database fixture is inconsistent.
- If fixture isolation breaks, host `/etc/default/useradd` could leak in and invalidate results.

**Study Notes**
- Compare this file with neighboring test cases to map which defaults each scenario is exercising.
- Trace where test harness injects `config/etc/default/useradd` into runtime environment.
- Cross-check expected assertions for `-n`, `-g`, shell/home defaults, and expiry fields against this fixture values.

