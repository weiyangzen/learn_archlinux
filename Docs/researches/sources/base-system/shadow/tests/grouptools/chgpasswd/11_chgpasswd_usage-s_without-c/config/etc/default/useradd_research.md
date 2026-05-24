# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/config/etc/default/useradd

Source group: `group-005685-c17474c4fd01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/config/etc/default/useradd`

**Purpose**
- Test-fixture copy of `/etc/default/useradd` used by a `shadow` test case (`chgpasswd` suite path).
- Provides deterministic `useradd` defaults so test behavior is reproducible and isolated from host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path (likely intentional test data).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` behavior from the `shadow` toolchain.
- Depends on test harness mounting/using this file as `/etc/default/useradd` inside the test environment.
- Indirect relation to `chgpasswd` tests through shared account-management environment defaults.

**Integration role**
- Acts as environment/config input in this test case directory.
- Helps ensure account creation defaults are known if any setup steps invoke `useradd` before/around `chgpasswd` checks.

**Risks / edge concerns**
- `SHELL=/bin/foobar` and old `EXPIRE` date are unsafe for real systems; should remain strictly test-only.
- If test harness accidentally leaks host config instead of this fixture, test outcomes may vary.
- Commented defaults (`SKEL`, mail spool) can hide behavior differences across environments if not explicitly controlled elsewhere.

**Study notes**
- In this file, comments are semantically important: they document when `GROUP` applies (`-n`) and default group-creation behavior.
- For debugging related failures, verify this exact file is the one being read at runtime (path mapping/chroot/container).

