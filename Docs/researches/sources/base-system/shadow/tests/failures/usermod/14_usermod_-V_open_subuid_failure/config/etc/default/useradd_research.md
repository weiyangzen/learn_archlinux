# Research: sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/default/useradd

Source group: `group-005638-c5c8f0be7ffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` default config (`/etc/default/useradd`) inside a failure-focused `usermod` test scenario.
- Provides explicit, deterministic defaults so account-creation-related behavior is predictable during test execution.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to test handling of configured shell values without relying on host defaults.
- `GROUP=10`: fixed default group ID when `-n` behavior depends on defaults.
- `HOME=/tmp`: fixed base home directory.
- `INACTIVE=12`: inactivity lockout interval after password expiry.
- `EXPIRE=2007-12-02`: hardcoded account expiry date (historical/past).
- Commented options document additional supported keys:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by Shadow utilities that parse `/etc/default/useradd` (primarily `useradd`; indirectly relevant for user-management test flows).
- Interacts with system account semantics (shell path validity, group IDs, home dir policy, expiry/inactivity logic).

**Integration role**
- Part of test-local config tree under `tests/failures/.../config/etc/default/`.
- Supports a failure case (`open_subuid_failure`) by pinning defaults, reducing environmental variance while the test targets subuid/open-path behavior.

**Risks**
- If reused outside isolated tests, values are unsafe/unrealistic (`/bin/foobar`, `HOME=/tmp`, expired date).
- Past `EXPIRE` can cause immediate expiry behavior, which may mask unrelated issues.
- Hardcoded numeric `GROUP=10` assumes distro-specific group layout.

**Study notes**
- Good file to inspect when tracing how Shadow parses defaults vs command-line overrides.
- Useful for understanding that test fixtures may intentionally contain invalid/edge values to stress parser and fallback behavior.

