# Research: sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/default/useradd

Source group: `group-008031-3cf0c7fa96e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` test case (`usermod` lock behavior). It provides deterministic defaults that `useradd(8)` would read during account creation in the test environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path to make default-shell sourcing visible in tests.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical value).
- Commented options show available knobs but are inactive:
  - `SKEL`
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by `useradd` logic from the `shadow` toolchain.
- Behavior depends on test harness placing this file at the expected path (`/etc/default/useradd`) inside the test root/chroot/container.
- Indirectly affects later `usermod` test state via how the user account was originally created.

### Integration role
Part of per-test configuration under `tests/usertools/usermod/.../config`, likely injected to isolate account defaults from host system defaults. Helps ensure reproducible preconditions for lock-related password tests.

### Risks / fragility
- Fixed `EXPIRE` in the past can create already-expired accounts; useful for edge coverage but can confound unrelated assertions if not intentional.
- `SHELL=/bin/foobar` may fail if execution/validation of shell path is enforced differently across builds.
- If test setup fails to mount/copy this file correctly, results may silently fall back to system defaults.

### Study notes
- Verify in adjacent test scripts whether assertions depend on any specific field here or only on account lock state.
- Cross-check how `useradd` in this test suite parses invalid/nonexistent shell and past expiry values.
- Compare with sibling test fixture configs to identify which defaults are intentionally varied for scenario isolation.

