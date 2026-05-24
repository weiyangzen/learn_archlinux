# Research: sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/default/useradd

Source group: `group-006907-5d5d56395c86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow`’s `useradd` behavior, providing default account-creation policy via `/etc/default/useradd`.
- Establishes deterministic defaults so split-group test cases can run with predictable user/group/home/shell settings.

**Important symbols / configuration**
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: fallback default primary group when `useradd -n` is used (instead of creating a user-private group).
- `HOME=/home`: base home directory prefix.
- `INACTIVE=-1`: disables automatic account lock after password expiry grace period.
- `EXPIRE=`: no default account expiration date.
- `SKEL=/etc/skel`: skeleton directory copied into new home.
- `CREATE_MAIL_SPOOL=no`: default is not to create a mail spool.

**Dependencies**
- Consumed by `useradd(8)` from the `shadow` suite.
- Semantics depend on command-line flags (`-n`, `-g`, etc.), as noted inline.
- Relies on presence/meaning of system paths (`/home`, `/etc/skel`, `/bin/sh`) in the test environment.

**Integration role**
- Acts as environment/config input for tests under `split_groups/01_useradd_split_group`.
- Helps verify group-handling logic while keeping unrelated defaults (shell, skel, expiry) explicit and stable.

**Risks / edge cases**
- `GROUP=100` is distro-conventional but not universal; tests can become environment-sensitive if GID mapping differs.
- Empty `EXPIRE` and `INACTIVE=-1` may mask expiry-related regressions in tests focused only on group behavior.
- `CREATE_MAIL_SPOOL=no` may diverge from systems expecting mailbox creation, affecting portability expectations.

**Study notes**
- Key behavioral branch: default private-group creation vs `-n` path using `GROUP`.
- For source tracing, correlate this fixture with `useradd` config parsing and test assertions around primary group assignment.
- Inline comments are part of the test contract: they document intended semantics and should be treated as specification cues.

