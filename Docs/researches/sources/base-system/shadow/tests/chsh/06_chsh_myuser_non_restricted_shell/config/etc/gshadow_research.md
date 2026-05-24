# Research: sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config/etc/gshadow

Source group: `group-004796-876a6f84d2d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config/etc/group`
- **Purpose**: Group database fixture for a `chsh` test environment.
- **Important symbols/config**:
  - `myuser:x:424242:` creates a dedicated primary group for `myuser`.
  - Standard Debian-like system groups are present (e.g., `sudo`, `users`, `nogroup`).
- **Dependencies**:
  - Must align with `passwd` GIDs (`myuser`/`myuser2` both use GID `424242`).
  - Should be mirrored by `gshadow` entries.
- **Integration role**:
  - Provides group-resolution context during account lookups while `chsh` runs in fixture root.
- **Risks**:
  - If GID mappings drift from `passwd`, test failures may look like shell-change failures but actually be identity-resolution issues.
- **Study notes**:
  - `myuser2` intentionally shares GID `424242` without a matching same-name group entry for `myuser2`, useful for coverage of non-1:1 user/group naming.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config/etc/gshadow`
- **Purpose**: Shadowed group database companion for the same fixture.
- **Important symbols/config**:
  - Most groups use `*` (locked/no group password).
  - `crontab`, `Debian-exim`, `myuser` use `x` placeholder.
- **Dependencies**:
  - Entry names should match `group` exactly.
- **Integration role**:
  - Ensures NSS/shadow tools see a complete group+gshadow pair in test root.
- **Risks**:
  - Name mismatch with `group` would produce misleading auth/group-management behavior in tests.
- **Study notes**:
  - No explicit group admins/members listed (`::`), keeping fixture minimal and focused on shell behavior.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config/etc/passwd`
- **Purpose**: User account fixture defining shells, UIDs/GIDs, and homes for `chsh` behavior.
- **Important symbols/config**:
  - `myuser:x:424242:424242::/home:/bin/bash`
  - `myuser2:x:424243:424242::/home:/bin/sh`
  - `Debian-exim` has `/bin/false` (non-login shell account pattern).
- **Dependencies**:
  - UID/GID links to `group`.
  - Password validity deferred to `shadow`.
  - Shell permissibility checked against `shells`.
- **Integration role**:
  - Primary source for current shell and target account identity used by `chsh`.
- **Risks**:
  - Shared home `/home` for both custom users is synthetic; if tests assume per-user homes, behavior may diverge.
  - Nonstandard UID/GID values are intentional but can expose parser assumptions.
- **Study notes**:
  - Directory name suggests this case targets `myuser` in a **non-restricted** shell state (`/bin/bash`).

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**:
  - `myuser` and `myuser2` share same MD5-crypt hash (`$1$...`).
  - `Debian-exim:!` is locked.
  - Standard aging fields present (`lastchg:min:max:warn`).
- **Dependencies**:
  - Username set must match `passwd`.
- **Integration role**:
  - Enables authenticated `chsh` test paths (when password checks are part of scenario).
- **Risks**:
  - MD5-crypt is weak by modern standards; acceptable for fixture, but not production-like.
  - Reused password hash can hide per-user auth edge cases.
- **Study notes**:
  - Presence of real hashes indicates tests may cover interactive/password-gated shell changes, not only root-driven edits.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config/etc/shells`
- **Purpose**: Allowed-login-shell whitelist for `chsh` validation.
- **Important symbols/config**:
  - Includes `/bin/bash`, `/bin/sh`, `/bin/rbash`, plus several historical shells.
  - `#/bin/zsh` is commented out while `/usr/bin/zsh` remains enabled.
- **Dependencies**:
  - `chsh` should validate requested shell path against this file (unless privileged bypass rules apply).
  - Current shells in `passwd` (`/bin/bash`, `/bin/sh`) are whitelisted.
- **Integration role**:
  - Central policy input for deciding whether a shell change is accepted/rejected.
- **Risks**:
  - Path-specific entries (`/usr/bin/zsh` vs `/bin/zsh`) can create subtle pass/fail differences.
  - Inclusion of `/bin/rbash` means restricted shell is considered valid, potentially relevant in adjacent tests.
- **Study notes**:
  - This fixture is tuned to test policy nuances: comments, duplicate families, and mixed path variants.

