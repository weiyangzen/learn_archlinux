# Research: sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/config/etc/default/useradd

Source group: `group-008027-c05984466895`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` test case `03_usermod-p_no_shadow_entry_but_shadow_enabled`.
- Provides a controlled `/etc/default/useradd` so account defaults are deterministic during the scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell to make default-shell usage visible in test behavior.
- `GROUP=10`: fixed default group when `useradd` is invoked with `-n`.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry grace period before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, implying defaults from tool behavior or other config sources.

**Dependencies**
- Consumed by Shadow tools that read `/etc/default/useradd` (`useradd` directly; test may involve `usermod` interactions after account creation).
- Depends on test harness mounting/using this file as `/etc/default/useradd` inside the test environment.

**Integration role**
- Establishes baseline account defaults likely used to create/prepare a user before exercising `usermod -p` under “shadow enabled but no shadow entry” conditions.
- Helps isolate whether failures come from shadow-entry handling rather than ambient system defaults.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, which can intentionally force expiration-related behavior and may confound unrelated assertions if not handled explicitly.
- `SHELL=/bin/foobar` likely does not exist; this is useful for detection but can break flows that validate shell existence.
- `GROUP=10` assumes that GID meaning is irrelevant or mocked in test context.
- Comment says `DHSELL` (likely typo for `DSHELL`/`SHELL`), indicating copied legacy documentation noise.

**Study notes**
- When reading this test, verify whether user creation in setup actually consumes these defaults or overrides them via CLI flags.
- Check companion test scripts/assertions for explicit expectations around expired accounts, shell value, and group assignment to avoid misattributing failures to `usermod -p` logic.

