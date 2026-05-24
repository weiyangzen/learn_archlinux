# Research: sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/data/passwd

Source group: `group-004806-f5c1bfe4ea09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/data/passwd`

**Purpose**
- Fixture `passwd` database for a `chsh` test case named `09_chsh_myuser_to_missing_shell`.
- Provides deterministic user/account state so the test can attempt changing `myuser`’s shell to a shell path expected to be missing.

**Important symbols / configuration**
- Canonical `/etc/passwd`-style 7-field entries: `name:passwd:uid:gid:gecos:home:shell`.
- Target accounts:
  - `myuser:x:424242:424242::/home:/bin/sh`
  - `myuser2:x:424243:424242::/home:/bin/sh`
- `myuser` is likely the actor/subject of the shell-change attempt.
- `myuser2` shares GID `424242`, useful for permission/group-behavior control in test isolation.
- Most system accounts mirror Debian-like defaults to make the fixture realistic and avoid edge behavior from missing core accounts.

**Dependencies**
- Consumed by Shadow’s `chsh` test harness and supporting fixture loader/scripts.
- Behavioral dependency on companion fixture files (typically `shells`, PAM/NSS stubs, expected outputs) in the same test directory, though not shown here.
- Depends on parser behavior for standard passwd formatting (newline-delimited records, colon-separated fields).

**Integration role**
- Acts as the identity source for the test sandbox, standing in for `/etc/passwd`.
- Enables reproducible validation of `chsh` behavior when requested shell is unavailable/nonexistent while known users exist.

**Risks / edge cases**
- Hardcoded UIDs/GIDs and account set may couple test expectations to specific harness assumptions.
- If companion fixtures diverge (e.g., shell listed in `shells` unexpectedly), test intent (“missing shell”) can silently weaken.
- Nonstandard home path (`/home` for both users, not per-user dirs) is acceptable for this test but could confuse unrelated checks if reused.

**Study notes**
- Read this together with:
  - the test driver for `09_chsh_myuser_to_missing_shell`,
  - expected stderr/exit-code assertions,
  - any `shells` fixture used to define valid login shells.
- Verify whether failure is expected due to:
  - shell path nonexistence on filesystem,
  - shell not present in allowed-shell list,
  - or both (important for interpreting regression scope).

