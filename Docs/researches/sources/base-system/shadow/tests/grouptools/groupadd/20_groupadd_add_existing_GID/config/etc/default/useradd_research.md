# Research: sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/default/useradd

Source group: `group-006088-26370196777e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/default/useradd`

**Purpose**
This is a test fixture for Shadow’s grouptools test case `20_groupadd_add_existing_GID`. It provides a deterministic `/etc/default/useradd` so account/group tooling reads known defaults during the test environment setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard shell path, useful to verify config parsing rather than real login behavior.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out (inactive).

**Dependencies**
- Parsed by Shadow `useradd` defaults logic (`/etc/default/useradd` format).
- Depends on test harness mounting/using this file under a controlled `config/etc/default/` tree.
- Uses key-value syntax and date format expected by Shadow tools.

**Integration role**
- Sits under a specific `groupadd` test case, so it likely supports deterministic state for tools interacting with user/group defaults in that scenario.
- Acts as static input, not executable logic.

**Risks / gotchas**
- Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date), so reusing this file outside tests could break real account creation.
- Comments reference distro-specific assumptions (e.g., Debian group notes); portability expectations should remain test-local.
- If parser behavior changes, this fixture may silently stop validating intended edge conditions unless assertions are explicit.

**Study notes**
- Check sibling fixtures and the test driver for this case to see which fields are actually asserted versus incidental.
- Verify whether `groupadd` path indirectly triggers reads of `useradd` defaults or this is just shared baseline config for the test root.

