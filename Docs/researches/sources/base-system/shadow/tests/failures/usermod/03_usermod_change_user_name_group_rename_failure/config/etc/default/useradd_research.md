# Research: sources/base-system/shadow/tests/failures/usermod/03_usermod_change_user_name_group_rename_failure/config/etc/default/useradd

Source group: `group-005594-bdbe37a42c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/03_usermod_change_user_name_group_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case tests around `usermod` username changes and group rename behavior.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and independent of host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to ensure tests do not depend on a valid interactive shell.
- `GROUP=10`: default primary group ID when `useradd -n` is used; comments clarify normal behavior vs explicit flags.
- `HOME=/tmp`: redirects default home base to a temporary path suitable for isolated test environments.
- `INACTIVE=12`: default inactivity grace period after password expiration.
- `EXPIRE=2007-12-02`: fixed historical account expiration date to force predictable aging/expiry semantics.
- Commented `SKEL` and `CREATE_MAIL_SPOOL`: documents optional defaults but keeps them inactive for this scenario.

**Dependencies**
- Parsed by Shadow `useradd(8)` logic (and indirectly relevant to `usermod` tests via account state/setup).
- Relies on the surrounding test harness to mount/use this file as effective `/etc/default/useradd`.

**Integration role in this failure test**
- Establishes baseline account defaults before running `usermod` rename/group-rename operations.
- Helps isolate the specific failure under test by pinning account creation defaults (shell, group, home, expiry behavior).

**Risks / edge cases**
- `EXPIRE` fixed to an old date can cause accounts to start expired, which may unintentionally influence unrelated checks if not expected by the test.
- Nonexistent shell (`/bin/foobar`) may trigger additional validation paths in some environments/tools.
- `GROUP=10` assumes expected GID mapping in test context; mismatch could create false negatives/positives.

**Study notes**
- Distinguish between effects on `useradd` setup vs `usermod` operation: this file mostly shapes preconditions.
- For debugging failures, verify whether test breakage is core rename logic or side effects from expired accounts/default group handling.
- Compare with sibling fixtures in other `failures/usermod/*` cases to identify which defaults are intentionally varied per scenario.

