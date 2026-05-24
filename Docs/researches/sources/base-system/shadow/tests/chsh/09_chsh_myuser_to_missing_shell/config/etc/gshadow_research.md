# Research: sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config/etc/gshadow

Source group: `group-004805-90fa1fa823cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config/etc/group`
- **Purpose**: Group database fixture for a `chsh` test case; provides baseline local groups and ensures `myuser` has a primary group entry.
- **Important symbols/config**: `myuser:x:424242:` defines GID `424242`; mostly standard Debian-like system groups are present.
- **Dependencies**: Must align with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: Supports NSS/group resolution during test execution so account lookups behave like a real system.
- **Risks**: If `myuser` group/GID mismatches `passwd`, test failures may look like shell-change failures but are actually identity-resolution issues.
- **Study notes**: `myuser2` (in `passwd`) also uses GID `424242`, so this file implicitly models shared primary group behavior.

### `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config**: `myuser:x::` exists; most groups are locked (`*`) while some use `x`.
- **Dependencies**: Group name parity with `/etc/group` is required.
- **Integration role**: Ensures tools reading secure group metadata do not fail due to missing gshadow entries.
- **Risks**: Divergence from `/etc/group` can cause auth/group-management edge failures unrelated to `chsh`.
- **Study notes**: Empty admin/member lists keep the scenario focused on shell-change behavior rather than group delegation.

### `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config/etc/passwd`
- **Purpose**: Core account fixture for the test; defines `myuser` and `myuser2`.
- **Important symbols/config**:
  - `myuser:x:424242:424242::/home:/bin/sh`
  - `myuser2:x:424243:424242::/home:/bin/sh`
  - Shell field starts at `/bin/sh` for both users.
- **Dependencies**: Must match `shadow` usernames and `group` GIDs; shell validity depends on `/etc/shells`.
- **Integration role**: Primary source `chsh` edits (shell field) and identity checks against current user.
- **Risks**: Shared home (`/home`) and shared primary group may introduce side effects in broader tests if filesystem/group assumptions leak.
- **Study notes**: Presence of a second user with same group helps catch bugs where code incorrectly targets by GID/group context instead of username.

### `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config**: `myuser` and `myuser2` have hash entries and standard aging fields (`:12991:0:99999:7:::`).
- **Dependencies**: Username parity with `/etc/passwd` is mandatory.
- **Integration role**: Enables realistic auth state for non-root `chsh` flows that may validate caller credentials.
- **Risks**: If password hashes or lock markers are altered, test outcome may shift from shell-validation failure to auth failure.
- **Study notes**: `Debian-exim` uses `!` (locked), demonstrating mixed account states in fixture.

### `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config/etc/shells`
- **Purpose**: Valid-shell allowlist used by `chsh` policy checks.
- **Important symbols/config**: Includes `/bin/sh` (current shell) and several alternatives; commented `#/bin/zsh` shows disabled entry style.
- **Dependencies**: `chsh` logic consults this file when validating requested shell paths.
- **Integration role**: Drives the “missing shell” scenario: target shell should be absent from this list and/or nonexistent.
- **Risks**: If a tested “missing” shell is accidentally added here, the case no longer exercises rejection logic.
- **Study notes**: Fixture mixes `/bin/*` and `/usr/bin/*` forms, useful for path-normalization/strict-string-match behavior checks.

