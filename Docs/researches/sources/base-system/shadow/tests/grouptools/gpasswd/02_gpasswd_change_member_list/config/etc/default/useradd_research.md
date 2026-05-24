# Research: sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/default/useradd

Source group: `group-005752-22c790e33ea7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults inside a `gpasswd` test scenario (`02_gpasswd_change_member_list`).
- Provides a controlled `/etc/default/useradd` so account-creation behavior is deterministic during test setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify default-shell propagation without relying on host defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies (per inline comment context).
- `HOME=/tmp`: sets default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical, deterministic fixture value).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional defaults not enabled here.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` implementation and parser for `/etc/default/useradd`.
- Indirectly depends on test harness wiring this file into the test environment (chroot/container/tmp root).

**Integration role**
- Although stored under a `gpasswd` test, this file likely supports prerequisite user/group creation steps used before member-list mutation checks.
- Keeps test behavior isolated from host machine defaults.

**Risks / gotchas**
- `SHELL=/bin/foobar` may fail if shell existence is validated in a given build/runtime path.
- `EXPIRE=2007-12-02` means accounts are expired in modern dates; can affect tests if expiry-sensitive logic is touched.
- `HOME=/tmp` and `GROUP=10` are environment-specific assumptions and unsuitable outside fixture use.

**Study notes**
- Verify which `useradd` options override these defaults (`-D`, `-s`, `-g`, `-b`, etc.).
- Check whether the tested flow actually reads this file directly or only during setup helpers.
- Compare behavior across Shadow versions for validation strictness on invalid shell paths.

