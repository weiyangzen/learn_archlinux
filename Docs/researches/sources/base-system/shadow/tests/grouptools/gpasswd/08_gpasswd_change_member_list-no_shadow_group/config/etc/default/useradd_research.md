# Research: sources/base-system/shadow/tests/grouptools/gpasswd/08_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005776-0e1c4fddab1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/08_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test case `gpasswd/.../08_gpasswd_change_member_list-no_shadow_group`.
- Provides a controlled `/etc/default/useradd` so account/group tooling behavior is deterministic during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell to verify config consumption.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options indicate optional knobs not active in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Parsed by `useradd(8)` (from shadow suite).
- Semantics tied to system account/group databases (`/etc/passwd`, `/etc/group`) and date handling in shadow tools.
- Indirectly relevant to `gpasswd` test flow via user/group state setup expectations.

**Integration role in this test area**
- Lives under test-local `config/etc/default/useradd`, suggesting this file is injected into an isolated test root/config tree.
- Helps validate behavior in a “no shadow group” scenario by fixing defaults that could otherwise vary by host distro.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail if code under test validates shell existence differently across environments.
- `EXPIRE` in the past (2007) can force immediate expiry/disabled states, potentially coupling test outcome to date logic.
- `GROUP=10` assumes numeric GID interpretation and may collide with distro-specific meanings if isolation is incomplete.
- `HOME=/tmp` could create side effects if tests are not properly sandboxed.

**Study notes**
- Confirm whether the harness bind-mounts or chroots this `config/etc/default/useradd`; host leakage would invalidate assumptions.
- Trace which exact test step reads this file (`useradd` invocation flags, especially `-n`/`-g`).
- Cross-check related fixtures in neighboring test cases to identify which fields are intentionally varied for assertion coverage.

