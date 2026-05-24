# Research: sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/default/useradd

Source group: `group-008218-9153e16ffb2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a `shadow` test scenario (`usermod` changing GID and moving home directory).
- Provides deterministic defaults so account-creation behavior in the test harness is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely a sentinel to verify config is actually read rather than falling back to system defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date, useful for deterministic checks).
- `SKEL` and `CREATE_MAIL_SPOOL` are intentionally commented out, preserving defaults/no-op behavior in this fixture.

**Dependencies**
- Consumed by `useradd(8)` behavior in shadow-utils tests.
- Indirectly interacts with test account setup that `usermod` later mutates (GID/home relocation flow).
- Depends on test environment honoring this file path as `/etc/default/useradd`.

**Integration role**
- Establishes baseline user attributes before `usermod` operations are exercised.
- Supports validating that `usermod` logic (GID change + home move) is robust even when account defaults are atypical.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail if any step requires executable/login-capable shell semantics.
- `EXPIRE=2007-12-02` can force immediate-expired account state, potentially coupling tests to expiration handling.
- `HOME=/tmp` may introduce collisions/cleanup sensitivity if test isolation is weak.
- `GROUP=10` assumes presence/meaning of GID 10 in fixture namespace.

**Study notes**
- Treat this as a **test-only config**, not production guidance.
- The unusual values are likely intentional probes for config loading and non-default-path behavior.
- When reading related tests, check whether they assert values directly or only rely on side effects during `useradd` + `usermod` transitions.

