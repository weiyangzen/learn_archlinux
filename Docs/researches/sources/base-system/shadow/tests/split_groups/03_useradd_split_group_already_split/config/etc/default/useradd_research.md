# Research: sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/default/useradd

Source group: `group-006915-556fe7d84517`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in a shadow test scenario (`split_groups/...already_split`).
- Provides deterministic baseline values so test behavior is driven by known config, not host defaults.

**Important symbols / configuration**
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: default group id when `useradd -n` is used (comment explains usual behavior otherwise is user-private group creation).
- `HOME=/home`: base home directory path.
- `INACTIVE=-1`: disable “auto-lock after password expiry” behavior (no inactivity limit).
- `EXPIRE=`: no default account expiration date.
- `SKEL=/etc/skel`: skeleton files source for new home dirs.
- `CREATE_MAIL_SPOOL=no`: do not create mail spool by default.

**Dependencies**
- Consumed by `useradd(8)` behavior during tests.
- Semantics depend on shadow tools parsing `/etc/default/useradd`.
- Interacts with system paths (`/etc/skel`, `/home`) and group database (`gid 100`).

**Integration role**
- Acts as injected `/etc/default/useradd` under test config root.
- Ensures split-group test exercises group-handling logic with stable defaults while avoiding side effects like mail spool creation.

**Risks / gotchas**
- `GROUP=100` is distro-assumption-sensitive (comments mention Debian); can mismatch environments if fixture is reused outside isolated test root.
- Empty `EXPIRE` and `INACTIVE=-1` may hide expiry-related edge cases in this specific test.
- `CREATE_MAIL_SPOOL=no` means tests won’t cover mail spool creation paths.

**Study notes**
- For this test family, focus on how `-n`, `-g`, and split group logic override or ignore `GROUP`.
- Cross-check where this fixture is mounted/read in test harness to confirm isolation from host `/etc/default/useradd`.


