# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/gshadow

Source group: `group-007659-e19781db2f72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/group`
- **Purpose**: Group database fixture for the `chpasswd-PAM` test case `29_chpasswd-e_no_shadow_entry`; defines static GID/name mappings used during account/password operations.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:GID:members`.
  - `x` in password field indicates group secrets are expected in `/etc/gshadow`.
  - Mostly empty member lists, so primary-group mapping (from `/etc/passwd`) is likely the main source of group association.
- **Dependencies**: Paired with `/etc/gshadow`; consumed by shadow tools and NSS `files` backend during test execution.
- **Integration role**: Provides a Debian-like system-group baseline so `chpasswd` behavior is tested in realistic account metadata.
- **Risks/observations**:
  - Contains groups without corresponding users in `/etc/passwd` (normal for system fixtures, but can confuse assumptions in tests/scripts).
  - Includes `nogroup` here, but no matching `nogroup` entry appears in provided `gshadow`.
- **Study notes**: Verify test harness tolerates minor group/gshadow asymmetry and that no step expects strict 1:1 parity.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/gshadow`
- **Purpose**: Secure group-shadow fixture complementing `/etc/group` for the same test scenario.
- **Important symbols/config**:
  - Format: `group:encrypted_password:admins:members`.
  - Most entries use `*` (group password disabled/locked).
  - `crontab` and `Debian-exim` use `x` instead of `*`, differing from most rows.
- **Dependencies**: Must align with `/etc/group` for group existence and GID semantics; read by shadow/group-management tooling.
- **Integration role**: Ensures test runs with gshadow-enabled semantics rather than simplified group-only behavior.
- **Risks/observations**:
  - Missing `nogroup` entry while `nogroup` exists in `/etc/group`.
  - Mixed `*`/`x` password-field conventions may be intentional but are worth confirming for deterministic parsing across tool versions.
- **Study notes**: If failures occur in group validation paths, check whether parser or validation logic enforces full group↔gshadow correspondence.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/passwd`
- **Purpose**: User account fixture defining login names, UID/GID, homes, and shells.
- **Important symbols/config**:
  - Format: `user:passwd_field:UID:GID:GECOS:home:shell`.
  - `x` in passwd field indicates password hashes are stored in `/etc/shadow`.
  - System-style non-login shells (`/bin/false`, `/bin/sh`) and service accounts are included.
- **Dependencies**: Coupled to `/etc/shadow` for password data and `/etc/group` for group identities.
- **Integration role**: Supplies account namespace that `chpasswd`/PAM will resolve when applying encrypted password updates (`-e` case).
- **Risks/observations**:
  - Small fixture set omits many group-only accounts; tests must not assume every group has a passwd entry.
  - UID/GID mappings are deterministic but legacy-like; any hardcoded expectations should match this exact file.
- **Study notes**: For a “no shadow entry” scenario, the triggering user is likely controlled by test input or runtime mutation, not obvious from static passwd content alone.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/shadow`
- **Purpose**: Password-aging and hash fixture for users defined in `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (locked/no password), `Debian-exim` uses `!` (locked).
  - Aging fields are set (`0:99999:7`) for deterministic policy behavior.
- **Dependencies**: Must correspond to `/etc/passwd` usernames; interpreted by PAM/shadow libraries and `chpasswd`.
- **Integration role**: Core data source for password update logic being tested; especially relevant for `-e` (pre-encrypted input) handling.
- **Risks/observations**:
  - Hash algorithm for `root` is old (MD5-crypt), which may interact with policy defaults in newer environments if not isolated.
  - Current static view appears to include shadow entries for listed passwd users; “no shadow entry” behavior may rely on test-time edits or a separate target user.
- **Study notes**: Inspect test driver/input files to identify which account is intentionally missing or removed when the case executes.

