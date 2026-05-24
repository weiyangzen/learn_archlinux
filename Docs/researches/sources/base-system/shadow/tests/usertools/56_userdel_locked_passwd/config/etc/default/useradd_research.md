# Research: sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/default/useradd

Source group: `group-007532-692ca185e420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usertools` suite, providing a controlled `/etc/default/useradd` used during `56_userdel_locked_passwd`.
- Sets explicit non-default account creation parameters so test behavior is deterministic and isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for `useradd`; intentionally unusual/nonstandard.
- `GROUP=10`: default group used with `useradd -n`; otherwise normal behavior is per-user primary group creation.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references (not active in this fixture).

**Dependencies**
- Consumed by Shadow `useradd(8)` logic in test environment.
- Semantics depend on parsing of `/etc/default/useradd` and interaction with account/group handling in Shadow tools.

**Integration role**
- Part of a test-specific config tree (`.../config/etc/default/useradd`) likely injected into a sandboxed rootfs/chroot for the test case.
- Supports repository-wide testing by ensuring `useradd` behavior is reproducible regardless of system-wide `/etc/default/useradd`.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be invalid on many systems; likely intentional, but can break assumptions if tests accidentally rely on executable shell presence.
- `EXPIRE=2007-12-02` is far in the past; if applied directly, created accounts may be immediately expired.
- `HOME=/tmp` can create collisions or cleanup issues in shared test environments.

**Study notes**
- For this test area, verify whether the test asserts strict reading of defaults versus override behavior by CLI flags.
- Check nearby test scripts for which keys are actually exercised (`SHELL`, `EXPIRE`, `INACTIVE`, or `GROUP`) versus merely carried as baseline fixture data.

