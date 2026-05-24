# Research: sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/default/useradd

Source group: `group-005554-28d2a8caa168`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/default/useradd`

**Purpose**
- Fixture configuration for a shadow `userdel` failure test (`08_userdel_open_passwd_failure`).
- Provides default `useradd(8)` settings in the test environment so account metadata is predictable during setup/teardown.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path, likely to test robustness against unusual defaults.
- `GROUP=10`: fixed default group ID when `useradd -n` behavior is relevant.
- `HOME=/tmp`: default base home directory for created users in this scenario.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical date, deterministic fixture value).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Consumed by shadow tools that read `/etc/default/useradd` (primarily `useradd`; indirectly impacts test users that `userdel` later operates on).
- Depends on test harness mounting/using this file at `etc/default/useradd` inside the fixture root.

**Integration role**
- Acts as baseline account-creation policy in this failure-test sandbox.
- Helps ensure user records are created with known attributes before executing the `userdel` failure path (`open_passwd_failure`).

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) may cause side effects if test logic unexpectedly validates shell existence.
- Expire date in the past can trigger account-state differences across code paths if any logic checks expiry.
- `GROUP=10` assumes consistent meaning of GID 10 in fixture; host leakage would be risky if isolation is weak.

**Study notes**
- For this test family, check how fixture defaults are injected (chroot/rootfs overlay) and whether `useradd` is invoked before `userdel`.
- Correlate with expected failure assertions to confirm this file is contextual setup, not the direct failure trigger.


