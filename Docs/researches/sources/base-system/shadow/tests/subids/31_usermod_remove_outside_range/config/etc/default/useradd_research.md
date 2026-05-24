# Research: sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/default/useradd

Source group: `group-007100-dcf025104a47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s account-management tests: it supplies a controlled `/etc/default/useradd` so `useradd` behavior is deterministic during the `subids/31_usermod_remove_outside_range` scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard default shell.
- `GROUP=10`: fixed default group when `-n` path applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity days after password expiry.
- `EXPIRE=2007-12-02`: hardcoded account expiry date (historical/past).
- Commented optional knobs:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd(8)` (and potentially related account tools that consult this defaults file).
- Used by the Shadow test harness via fixture-style config injection under `tests/.../config/etc/default/`.

### Integration role
- Provides a predictable default-account policy context while the test focuses on subid/usermod range-removal behavior.
- The unusual values help ensure code paths are using fixture data rather than host defaults.

### Risks / gotchas
- Nonexistent shell (`/bin/foobar`) can break tests if shell validity checks are strict in the environment.
- Very old `EXPIRE` date may trigger expiry-related side effects if test setup accidentally creates real users with these defaults.
- Behavior may vary if distro patches alter `/etc/default/useradd` parsing semantics.

### Study notes
- Correlate with the test driver/assertions in the same `31_usermod_remove_outside_range` directory to see which fields are actually asserted vs. just environmental noise.
- Compare with neighboring test fixtures to identify which defaults are intentionally varied for boundary coverage.

