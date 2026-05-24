# Research: sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/default/useradd

Source group: `group-007132-192304fd7345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` test case `39_usermod_-w_invalid_range`, providing a controlled `/etc/default/useradd` so user/account defaults are deterministic during the test run.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure test logic is not coupled to a real shell default.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is exercised.
- `HOME=/tmp`: forces predictable home base path.
- `INACTIVE=12`: default inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical/expired value).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd(8)` default parsing logic (`/etc/default/useradd` semantics).
- Indirectly affects tests invoking `useradd`/`usermod` in this scenario.
- Depends on test harness mounting/copying this config into the test rootfs/environment.

### Integration role
Acts as environmental input for the subids/usermod invalid-range test, isolating behavior from host machine defaults and making assertions reproducible across systems.

### Risks
- Historical `EXPIRE` date may trigger unexpected interactions if test code accidentally evaluates account expiry paths.
- Nonexistent shell (`/bin/foobar`) can cause side effects if any step assumes login shell executability.
- `GROUP=10` may not map to expected named group in all minimal test environments unless fixture/group DB is aligned.

### Study notes
- Cross-check the paired test script to see which keys are actually read versus inert noise.
- Verify whether `usermod -w` path should be independent from these defaults; if so, this file is mainly regression-hardening context.
- Confirm fixture consistency with neighboring test cases in `tests/subids/*/config/etc/default/useradd` for intended variance.

