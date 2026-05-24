# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/default/useradd

Source group: `group-005693-514ed4e0e7dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in a `shadow` test scenario (`chgpasswd` invalid `-c` usage case).
- Provides deterministic `useradd` defaults inside the test config tree rather than relying on host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path (likely intentional to control or stress behavior).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical/static).
- Commented (inactive): `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by `useradd(8)` semantics in `shadow` tooling.
- Indirectly affects tests that create users as part of `chgpasswd`-related workflows.

**Integration role**
- Acts as environment shaping for test execution under `tests/grouptools/chgpasswd/.../config`.
- Ensures predictable account-creation defaults during test setup/auxiliary commands.

**Risks / edge cases**
- `/bin/foobar` may not exist; user creation/login behavior can fail if shell validation/use is triggered.
- `EXPIRE=2007-12-02` is long in the past, so created accounts may be immediately expired in realistic flows.
- `HOME=/tmp` can cause collisions/cleanup sensitivity in shared or parallel test runs.
- `GROUP=10` assumes stable meaning of GID 10 in test environment.

**Study notes**
- For this test family, verify whether `chgpasswd` path directly reads these defaults or only setup tools do.
- Check adjacent fixtures to see whether unusual values (`/bin/foobar`, past `EXPIRE`) are deliberate negative-test signals or generic test isolation defaults.

