# Research: sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/default/useradd

Source group: `group-008092-a0ae091cd566`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case (`20_usermod_usage-p-U_exclusive`) that overrides `/etc/default/useradd` defaults. It creates a controlled baseline so command-line behavior can be validated against known defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default shell to make shell-default effects easy to detect.
- `GROUP=10`: default group ID used when `-n` behavior is involved.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: default inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (intentionally explicit, old date).
- Commented toggles:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

### Dependencies
- Consumed by Shadow user-management tooling (`useradd` defaults parser), indirectly affecting `usermod`-related test expectations.
- Relies on test harness staging this file as `/etc/default/useradd` in an isolated test environment.

### Integration role
- Part of a scenario-specific config bundle under `tests/usertools/usermod/.../config`.
- Ensures `-p` and `-U` exclusivity/usage-path tests are insulated from host system defaults and receive deterministic inputs.

### Risks / edge cases
- `EXPIRE` in the past can trigger immediate-expiry semantics; tests must account for that rather than real-world defaults.
- Fake shell path (`/bin/foobar`) may fail in non-isolated execution if code validates shell existence.
- GID `10` meaning varies by distro; safe only if test is namespace/chroot isolated.
- If harness accidentally merges with host config instead of replacing it, outcomes become non-deterministic.

### Study notes
- Useful file for understanding which `useradd` defaults can leak into `usermod` behavior in tests.
- Compare with neighboring test fixtures to see which fields are intentionally varied per scenario.
- Verify in harness scripts whether this file is copied, bind-mounted, or templated into test rootfs.

