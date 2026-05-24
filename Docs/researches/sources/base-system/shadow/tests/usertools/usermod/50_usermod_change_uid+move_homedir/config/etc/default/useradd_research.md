# Research: sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/default/useradd

Source group: `group-008214-fb15c4000c2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` user tools: provides a controlled `/etc/default/useradd` used during the `usermod` scenario (`change_uid+move_homedir`).
- Ensures user creation defaults are deterministic inside the test environment.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell value (likely intentional test data).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out, so defaults for those remain unset in this fixture.

**Dependencies**
- Parsed by `useradd(8)` behavior in `shadow` tools.
- Indirectly affects downstream `usermod` test behavior by shaping initial account state before UID/home changes.

**Integration role**
- Located under a test-case-specific `config/...` tree, so it is intended to be injected into the test runtime filesystem rather than system-wide config.
- Supports reproducible setup for account metadata before `usermod` operations are validated.

**Risks / caveats**
- Hardcoded legacy values (`EXPIRE=2007-12-02`) may trigger edge behavior and can be confusing if mistaken for production defaults.
- Nonexistent shell path (`/bin/foobar`) can cause failures if any step validates shell executability instead of treating it as inert fixture data.
- Assumes date parsing format compatibility (`YYYY-MM-DD`) in the tested toolchain.

**Study notes**
- Correlate with the test driver in the same `50_usermod_change_uid+move_homedir` directory to confirm which fields are asserted vs. incidental.
- Verify whether test setup creates users via `useradd` (thereby consuming this file) before `usermod` runs.

