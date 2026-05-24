# Research: sources/base-system/shadow/tests/usertools/39_usermod_-c_invalid_comment/config/etc/gshadow

Source group: `group-007463-71199abff83e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/39_usermod_-c_invalid_comment/config/etc/group`

- **Purpose**: Group database fixture for the `usermod -c` invalid-comment test scenario; establishes deterministic supplementary-group state before the test mutation.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `adm`, etc.) with fixed GIDs.
  - Test-relevant regular groups/users: `users:x:100:foo`, `foo:x:1000:`, `foo2:x:1001:`.
  - Membership edges for `foo`/`root` across groups (`adm`, `lp`, `fax`, `floppy`) to detect unintended side effects.
- **Dependencies**: Must stay consistent with `etc/gshadow` group names and membership semantics, and with `etc/passwd` primary GIDs for `foo`/`foo2`.
- **Integration role**: Read by shadow utilities during account modification; used to verify `usermod -c` does not corrupt or unexpectedly rewrite group membership.
- **Risks**:
  - Drift vs `gshadow` can cause false failures unrelated to comment validation.
  - Unexpected rewrites of ordering or membership can obscure the specific `-c` behavior under test.
- **Study notes**: Focus on whether post-test diffs touch this file at all; for `-c` tests, changes here are usually unintended.

## `sources/base-system/shadow/tests/usertools/39_usermod_-c_invalid_comment/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture for group metadata/password/admin/member fields during the same test.
- **Important symbols/configuration**:
  - Parallel entries for groups in `etc/group`.
  - Mixed lock/password markers (`*` and `x`) on entries like `crontab` and `Debian-exim`.
  - Explicit admin/member patterns (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`) useful for detecting accidental normalization.
- **Dependencies**: Coupled to `etc/group` names and logical membership; utilities may rewrite both files together.
- **Integration role**: Ensures group-shadow synchronization behavior is stable while testing invalid GECOS/comment handling in `usermod`.
- **Risks**:
  - Inconsistencies with `etc/group` can trigger repair logic and hide the intended assertion.
  - Formatting/order changes may produce noisy diffs.
- **Study notes**: Verify whether test expectations allow no-op formatting changes; if strict, this file is a common source of brittle failures.

## `sources/base-system/shadow/tests/usertools/39_usermod_-c_invalid_comment/config/etc/passwd`

- **Purpose**: Primary account fixture and likely main target of `usermod -c`; the GECOS/comment field is column 5.
- **Important symbols/configuration**:
  - Test users: `foo` and `foo2` with empty GECOS fields (`::`) and `/bin/false` shells.
  - System/service users with varied GECOS content (`root`, `list`, `gnats`) provide realistic baseline.
  - UID/GID mapping aligns with dedicated groups (`foo:1000`, `foo2:1001`).
- **Dependencies**: Must align with `etc/shadow` account set and with group IDs in `etc/group`.
- **Integration role**: Core file for validating invalid comment rejection: expected behavior is typically reject input and preserve this file unchanged (or only controlled changes).
- **Risks**:
  - If parser accepts/rejects characters differently across locales/build options, expected outcome may vary.
  - Any accidental edit to non-target users can invalidate test intent.
- **Study notes**: Diff field 5 specifically for target user(s); also confirm untouched UID/GID/home/shell fields to catch collateral regressions.

## `sources/base-system/shadow/tests/usertools/39_usermod_-c_invalid_comment/config/etc/shadow`

- **Purpose**: Authentication/aging fixture paired with `passwd`, used to ensure `usermod -c` does not affect password state.
- **Important symbols/configuration**:
  - `root` has a hash; most system accounts are locked with `*`; test users and `Debian-exim` use `!`.
  - Aging fields are populated (`lastchg`, `min`, `max`, `warn`) with consistent defaults.
- **Dependencies**: Entry set/order should mirror `etc/passwd` usernames.
- **Integration role**: Guardrail file for side-effect detection; comment-field operations should not mutate password hashes or aging metadata.
- **Risks**:
  - Tooling that rewrites shadow formatting/order can introduce noisy failures.
  - Account-set mismatch vs `passwd` can trigger unrelated account database errors.
- **Study notes**: In this test family, any mutation here is suspicious unless explicitly expected by harness logic.

