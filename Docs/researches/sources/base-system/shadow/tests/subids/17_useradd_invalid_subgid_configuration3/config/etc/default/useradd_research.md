# Research: sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/config/etc/default/useradd

Source group: `group-007044-894ab5997d57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a Shadow test scenario (`invalid_subgid_configuration3`).
- Provides deterministic account-creation defaults so the test can isolate behavior under invalid subordinate GID configuration conditions.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for validating that defaults are read/applied without requiring a real login shell.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving those behaviors to built-in defaults in test runtime.

**Dependencies**
- Consumed by Shadow’s `useradd` test execution environment (path mirrors `/etc/default/useradd`).
- Semantics depend on `useradd` option handling (`-n`, `-g`, defaults parsing).
- Interacts indirectly with broader test setup for subid/subgid validation.

**Integration role**
- Acts as an input config artifact, not executable code.
- Helps reproduce a controlled baseline for account creation attributes while the test targets subgid error handling.

**Risks / edge cases**
- Hardcoded `EXPIRE` date in the past can trigger account-expired outcomes that may confound assertions if not intentionally expected.
- Invalid shell path may mask unrelated failures if a test later assumes shell executability.
- `GROUP=10` is environment-sensitive if group mappings differ in test harness assumptions.
- Commented options mean behavior may drift if upstream defaults change.

**Study notes**
- In this fixture, no explicit subgid-related keys are present; the subgid failure being tested is likely driven by other files in the same test case.
- When reviewing failing results, separate effects caused by this defaults file (shell/home/expiry/group) from true subgid configuration errors.

