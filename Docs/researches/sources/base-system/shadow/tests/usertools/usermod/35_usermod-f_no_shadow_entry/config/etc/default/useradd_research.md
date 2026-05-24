# Research: sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/config/etc/default/useradd

Source group: `group-008152-6a881911799d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` test case `35_usermod-f_no_shadow_entry`.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic when user defaults are read, especially in scenarios involving `-f` (inactive days) and unusual account state (`no_shadow_entry`).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell, useful to verify defaults are read from fixture rather than host system.
- `GROUP=10`: default group used when relevant flags are passed (`-n` behavior noted in comments).
- `HOME=/tmp`: default base home dir for account creation paths.
- `INACTIVE=12`: default post-password-expiry disable window (core to `-f` semantics).
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so test relies on built-in behavior for those.

**Dependencies**
- Consumed by Shadow user-management tools (`useradd`/`usermod`) during test execution.
- Depends on parser behavior for `/etc/default/useradd` key/value format and comment handling.

**Integration role in test suite**
- Acts as environment input under `config/etc/default/useradd` for this specific test sandbox.
- Helps isolate regression behavior from distro/host defaults by pinning values inside test data.

**Risks / edge cases**
- Hardcoded historical `EXPIRE` date can trigger immediate-expiry behavior; good for testing but brittle if assertions assume “valid future” semantics.
- Nonexistent `/bin/foobar` shell may fail in flows that validate shell existence; this is likely intentional but can cause false negatives if test scope expands.
- `GROUP=10` and `HOME=/tmp` may not match host conventions, so tests must remain fully sandboxed.

**Study notes**
- For this case, focus on how `usermod -f` resolves precedence between CLI flags, shadow entry presence/absence, and defaults from this file.
- Cross-check expected outputs against `INACTIVE=12` to confirm whether defaults are applied, ignored, or overridden when no shadow entry exists.

