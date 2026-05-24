# Research: sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/config/etc/gshadow

Source group: `group-008159-6d0379e3404a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static group database fixture for `usermod` test `37_usermod_move_nonexistent_homedir`; defines baseline primary/supplementary groups before mutation.
- **Important symbols/configuration**:
  - `foo:x:1000:` creates user-private group for UID/GID pairing.
  - `users:x:100:foo` makes `foo` a supplementary member of `users`.
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) emulate realistic distro state.
- **Dependencies**:
  - Must align with `passwd` primary GIDs (notably `foo` → GID `1000`).
  - Must align with `gshadow` group names.
- **Integration role**: Input read by `usermod`/NSS lookups during test; validates account edits don’t corrupt group memberships while handling home-directory move logic.
- **Risks/edge cases**:
  - Any drift between `group` and `gshadow` entries can cause test failures unrelated to homedir behavior.
  - Supplementary membership of `foo` in `users` may surface unintended side effects if test assertions are too broad.
- **Study notes**: Presence of both `users` membership and private `foo` group suggests fixture checks account consistency beyond just homedir path changes.

### `config/etc/gshadow`
- **Purpose**: Shadowed group-password/admin/member metadata companion to `group` fixture.
- **Important symbols/configuration**:
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, mirroring distro-style variation.
  - `foo:*::` exists, matching `group` entry.
- **Dependencies**:
  - One-to-one group-name synchronization with `group` is required.
  - Parsed by shadow utilities when group metadata updates are triggered.
- **Integration role**: Ensures test runs against full shadow-group environment, not just plain `/etc/group`.
- **Risks/edge cases**:
  - Missing `foo` or mismatched ordering/name can break or skew usermod behavior in group-update paths.
- **Study notes**: No explicit admins/members here; membership for `foo` is carried in `group`, so this file mainly validates compatibility/presence.

### `config/etc/passwd`
- **Purpose**: Primary account fixture for usermod scenario; defines user identities, UIDs/GIDs, home dirs, shells.
- **Important symbols/configuration**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target account.
  - Home directory set to `/home/foo` (key for “move nonexistent homedir” case).
  - System accounts create realistic baseline noise.
- **Dependencies**:
  - `foo` UID/GID must match `group`/`shadow`/`gshadow`.
  - Homedir path interacts with filesystem state created by test harness (not shown here).
- **Integration role**: Core input to `usermod` for resolving current home path and account metadata before `-d/-m` operations.
- **Risks/edge cases**:
  - If harness accidentally creates `/home/foo`, this fixture no longer represents “nonexistent homedir”.
  - Shell `/bin/false` indicates non-login user; some helper scripts may assume interactive shells and fail if reused.
- **Study notes**: `foo` has no GECOS/comment, minimizing unrelated field effects during mutation checks.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd`; required by shadow tools for account updates.
- **Important symbols/configuration**:
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.
  - Common aging tuple (`12977:0:99999:7`) across most accounts.
  - `root` has a hash, others mostly `*` or `!`.
- **Dependencies**:
  - Account-name parity with `passwd` required.
  - Format must remain valid for shadow library parsing during usermod execution.
- **Integration role**: Provides full account-state context so `usermod` runs in realistic shadow-enabled mode when modifying `foo`.
- **Risks/edge cases**:
  - Name mismatch with `passwd` can trigger hard failures before homedir logic is exercised.
  - Locked state (`!`) may influence tools/scripts that attempt authentication during setup.
- **Study notes**: Test focus is likely filesystem/home-move behavior, but this file prevents false negatives from missing shadow metadata.

