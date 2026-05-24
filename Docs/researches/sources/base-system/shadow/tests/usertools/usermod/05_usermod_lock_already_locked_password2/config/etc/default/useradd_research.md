# Research: sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/default/useradd

Source group: `group-008034-4c2cd9a24363`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults within a `shadow` `usermod` test scenario (`lock_already_locked_password2`).
- Provides deterministic account-creation defaults so preconditions for `usermod` lock behavior are reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify default propagation without depending on host defaults.
- `GROUP=10`: default group ID used when `useradd -n` behavior applies (per inline comment).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options (not active in this fixture).

**Dependencies**
- Consumed by `useradd` logic that reads `/etc/default/useradd`.
- Indirectly affects `usermod` tests when users are created/seeded before lock operations.
- Parsing/behavior depends on `shadow` tools’ config reader and date handling.

**Integration role**
- Acts as a controlled config layer in the test environment (`config/etc/default/useradd`) rather than system-wide runtime config.
- Helps isolate test behavior from host distro defaults (shell, home base, expiry policy).

**Risks**
- `SHELL=/bin/foobar` may break assumptions if tests accidentally require executable login shell.
- Historical `EXPIRE` date can trigger immediate-expired-account paths, which may mask or confound lock-related assertions.
- Semantics around `GROUP` and `-n` can vary if test setup changes how users are created.

**Study notes**
- For this test family, verify where users are created and whether these defaults are actually exercised before `usermod -L` checks.
- Track whether failures are due to lock logic or side effects from expired/inactive defaults.
- Compare with sibling test fixtures to identify which fields are intentionally varied for scenario coverage.

