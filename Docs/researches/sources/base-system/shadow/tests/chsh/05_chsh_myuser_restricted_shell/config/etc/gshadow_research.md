# Research: sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config/etc/gshadow

Source group: `group-004794-fd89689ab537`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config/etc/group`
- **Purpose**: Group database fixture for a `chsh` test scenario.
- **Important symbols/config**:
  - `myuser:x:424242:` defines primary group `myuser` (GID 424242).
  - Mostly standard Debian-like system groups included for realistic baseline.
- **Dependencies/integration role**:
  - Must align with `passwd` GIDs (`myuser` and `myuser2` both use GID 424242).
  - Paired with `gshadow` entries for group-security consistency.
- **Risks**:
  - If GID mappings drift from `passwd`, test behavior may fail for unrelated reasons.
- **Study notes**:
  - `myuser2` is not listed as a member here, which is normal since primary-group linkage is via `passwd` GID.

### FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config/etc/gshadow`
- **Purpose**: Shadowed group metadata fixture corresponding to `group`.
- **Important symbols/config**:
  - Most entries use `*` (locked/no group password); a few use `x`.
  - `myuser:x::` exists, matching `group`’s `myuser` group.
- **Dependencies/integration role**:
  - Should remain name-aligned with `group` entries to avoid parser/consistency issues in NSS/shadow tooling.
- **Risks**:
  - Inconsistency with `group` can create false negatives in account-management tests.
- **Study notes**:
  - No explicit admins/members set; this fixture is focused on structural validity, not group delegation behavior.

### FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config/etc/passwd`
- **Purpose**: User account fixture driving `chsh` behavior.
- **Important symbols/config**:
  - `myuser:x:424242:424242::/home:/bin/bash`
  - `myuser2:x:424243:424242::/home:/bin/sh`
  - `myuser` shell is `/bin/bash`, while `/etc/shells` in this fixture does **not** list `/bin/bash`.
- **Dependencies/integration role**:
  - Core link to `shells`: shell-list membership determines valid/“restricted” shell handling in `chsh`.
  - UID/GID and names must match `shadow` and `group`.
- **Risks**:
  - `/home` (not per-user path) may be intentionally synthetic; avoid assuming real homedir semantics.
  - If shell paths change in fixture, the restricted-shell premise may disappear.
- **Study notes**:
  - This file likely encodes the key test condition: `myuser` appears to have a non-listed login shell.

### FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**:
  - `myuser` and `myuser2` share identical `$1$...` hashes (MD5-crypt format).
  - `Debian-exim:!:` is locked; many system accounts are `*`.
  - Aging fields are populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies/integration role**:
  - Username set must match `passwd`.
  - Enables authentication flows if `chsh` test path requires password prompt validation.
- **Risks**:
  - MD5-crypt is obsolete/insecure for production; acceptable here as deterministic test data.
  - Shared user hashes reduce realism but simplify fixture maintenance.
- **Study notes**:
  - Presence of valid hashes for both test users suggests tests may exercise authenticated non-root `chsh` paths.

### FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config/etc/shells`
- **Purpose**: Allowed-login-shell policy fixture central to this test.
- **Important symbols/config**:
  - Includes `/bin/sh`, `/bin/rbash`, etc.
  - Excludes `/bin/bash` (not present), and includes a commented `#/bin/zsh` line.
- **Dependencies/integration role**:
  - Directly affects `chsh` validation and restricted-shell logic for entries in `passwd`.
  - Interacts with `myuser` current shell (`/bin/bash`) to trigger test condition.
- **Risks**:
  - Small edits (adding `/bin/bash`) would fundamentally change expected behavior.
  - Commented entries should remain comments; parser behavior should ignore them.
- **Study notes**:
  - This file is the likely “switch” for the `myuser_restricted_shell` case: current shell not in allowed list.

