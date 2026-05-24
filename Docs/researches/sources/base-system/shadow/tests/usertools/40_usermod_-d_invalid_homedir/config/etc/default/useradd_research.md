# Research: sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/default/useradd

Source group: `group-007468-e77f7895af3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/default/useradd`

### Purpose
Test fixture for Shadow `usertools` tests. It provides a non-default `/etc/default/useradd` configuration used during `40_usermod_-d_invalid_homedir`, so test behavior is controlled and reproducible rather than relying on host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell; helps ensure tests don’t accidentally depend on a real shell default.
- `GROUP=10`: default group when `useradd -n` is used.
- `HOME=/tmp`: base home directory default.
- `INACTIVE=12`: password inactivity grace period in days.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented options:
  - `SKEL` (skeleton files directory)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by Shadow tools (`useradd` primarily; indirectly relevant to `usermod` tests that rely on account defaults/state).
- Depends on parser semantics of `/etc/default/useradd` in Shadow utilities.

### Integration role
- Lives under a test-specific path, indicating it is mounted/copied into an isolated test environment.
- Acts as deterministic input for the test case around invalid home-directory handling, reducing environmental variance.

### Risks / gotchas
- `SHELL=/bin/foobar` and `EXPIRE=2007-12-02` are intentionally unrealistic; if reused outside test scope, account creation/login behavior may fail unexpectedly.
- `HOME=/tmp` can mask directory-policy issues that would appear with normal `/home`.
- Test correctness may silently depend on these exact values; changing them can alter failure mode and assertions.

### Study notes
- The file is designed as a controlled config override, not production guidance.
- For understanding test intent, correlate with the corresponding test script (`40_usermod_-d_invalid_homedir`) to see which fields are asserted vs. incidental.

