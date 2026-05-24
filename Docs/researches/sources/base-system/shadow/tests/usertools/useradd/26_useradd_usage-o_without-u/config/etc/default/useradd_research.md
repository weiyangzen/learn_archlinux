# Research: sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/config/etc/default/useradd

Source group: `group-007799-69b7a5edd730`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in a specific shadow test case (`26_useradd_usage-o_without-u`). It provides `/etc/default/useradd` values that influence how `useradd` behaves when options are incomplete/invalid in this scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify `useradd` consumes config defaults without requiring a valid interactive shell.
- `GROUP=10`: default group ID when `-n` is used (per comment).
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: password inactivity grace period before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date (static, clearly in the past).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references, indicating optional behavior not enabled in this fixture.

### Dependencies
- Parsed by shadow’s `useradd(8)` implementation from `/etc/default/useradd`.
- Behavior depends on test harness mounting or injecting this file as the effective default config.
- Semantics rely on shadow option handling (`-n`, `-g`, defaults for shell/home/expiry).

### Integration role
Acts as deterministic input to isolate default-resolution logic in the test case. The unusual defaults help detect whether `useradd` is reading this file and applying values during user creation or argument validation.

### Risks / edge cases
- `EXPIRE` in the past can cause immediate-expired accounts, which may affect assertions if test expectations are broad.
- Nonexistent shell (`/bin/foobar`) can fail in downstream login/runtime checks, though may be acceptable for creation-time tests.
- Hardcoded numeric group (`10`) is distro/environment-sensitive if interpreted against real group DB in non-isolated runs.

### Study notes
- For this case, verify whether assertions target:
  1. CLI usage/validation for `-o` without `-u`, and/or  
  2. side effects from defaults loading.
- Compare with neighboring test fixtures to see which fields are intentionally varied for coverage.
- Confirm whether this file is used only for parsing/validation or also for actual account materialization in the test flow.

