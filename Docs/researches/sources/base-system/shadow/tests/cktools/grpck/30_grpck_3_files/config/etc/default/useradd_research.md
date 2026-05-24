# Research: sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/default/useradd

Source group: `group-004923-65b3e4693330`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `cktools/grpck` scenario (`30_grpck_3_files`) that simulates an `/etc/default/useradd` configuration file. It provides deterministic defaults for account creation behavior during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing tolerance to odd defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional controls:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` logic in Shadow tooling.
- Indirectly relevant to `grpck` test flow if test setup creates/inspects users/groups with these defaults.
- Assumes parser behavior for classic `KEY=VALUE` config format in `/etc/default/useradd`.

### Integration role
- Lives under test data tree, not production config.
- Acts as controlled input so test expectations can validate behavior across multiple account/group-related files.
- Likely paired with other fixture files in the same test case (`3_files`) to exercise consistency checks.

### Risks / edge cases
- `SHELL=/bin/foobar` may be invalid on real systems; if this fixture leaks into runtime env, user creation could fail or produce unusable accounts.
- `EXPIRE=2007-12-02` is in the past; could force immediate-expired accounts in test-created users.
- `HOME=/tmp` is unusual and can create cleanup/isolation issues if tests are not sandboxed.
- `GROUP=10` is distro-dependent and may not map to expected group name outside fixture assumptions.

### Study notes
- Confirm in surrounding test harness whether the goal is parser validation vs semantic validation (invalid-but-parseable values suggest robustness testing).
- Check companion fixture files in `30_grpck_3_files` to understand what cross-file invariant `grpck` is expected to enforce.
- Trace how test invokes tools (`useradd`, `grpck`, wrappers) to see which fields are actually read vs inert in this scenario.

