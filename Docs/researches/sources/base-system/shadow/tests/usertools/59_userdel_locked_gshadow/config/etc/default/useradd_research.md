# Research: sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/default/useradd

Source group: `group-007544-ea3ae0586a2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd(8)` defaults in the Shadow test suite (path indicates it is scoped to `59_userdel_locked_gshadow`).
  - Provides deterministic, non-system defaults so tests can verify behavior without relying on host `/etc/default/useradd`.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally nonstandard default shell.
  - `GROUP=10`: default primary group when `-n` is used.
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: disables account 12 days after password expiration.
  - `EXPIRE=2007-12-02`: fixed account expiration date.
  - `SKEL` and `CREATE_MAIL_SPOOL` are present as commented reference knobs (not active in this fixture).

- **Dependencies**
  - Parsed by Shadow’s `useradd` logic (`/etc/default/useradd` semantics).
  - Behavior interacts with account/group tooling (`useradd`, and indirectly later `userdel` test flows).
  - Depends on test harness correctly injecting this file into the test environment’s `/etc/default/useradd`.

- **Integration role**
  - Establishes controlled defaults that influence how test users are created before deletion/locking scenarios.
  - Helps isolate `usertools` test behavior from distro-specific host defaults.

- **Risks / edge cases**
  - `SHELL=/bin/foobar` may fail if code path validates shell existence; useful for negative-path testing but fragile if validation rules change.
  - `EXPIRE=2007-12-02` is long-expired; any test depending on “active account” assumptions can break if time-sensitive logic is exercised.
  - `GROUP=10` and `HOME=/tmp` can collide with environment assumptions if fixture isolation is incomplete.

- **Study notes**
  - Verify in related test scripts whether assertions depend on these exact values vs only presence.
  - Check whether `-n`, home creation, and expiry handling are explicitly covered in this test case.
  - Confirm this file is always sandboxed to test rootfs and never read from host runtime config.

