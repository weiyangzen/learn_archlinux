# Research: sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/gshadow

Source group: `group-006643-b684bf43f7d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for `shadow` `newusers` test case `12_update_shell`; defines group database before running the update.
- **Important symbols/config**:
  - Standard format: `group_name:passwd_field:GID:members`.
  - `foo:x:65535:foo` is the key custom entry (high GID edge value, explicit member).
  - Mix of core system groups (`root`, `daemon`, `sudo`, etc.) and Debian-specific service groups (`Debian-exim`).
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs.
  - Should normally pair with `/etc/gshadow` entries for same group names.
- **Integration role**:
  - Provides group resolution context while `newusers` updates account attributes (here, likely shell updates) without breaking UID/GID/group mappings.
- **Risks/observations**:
  - `foo` uses GID `65535` (boundary-ish value), useful for catching overflow/handling assumptions.
  - Presence/absence mismatches against `gshadow` can expose sync behavior bugs.
- **Study notes**:
  - Verify whether test expects group DB rewrite, preservation, or no-op when only shell changes.

### `sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/gshadow`

- **Purpose**: Shadow group fixture paired with `/etc/group` for privileged group metadata.
- **Important symbols/config**:
  - Format: `group_name:passwd_field:admins:members`.
  - Most entries use `*` (no valid group password); `crontab` and `Debian-exim` use `x`.
  - No `foo` entry appears here.
- **Dependencies**:
  - Logically coupled to `/etc/group`; name set should usually match.
  - Read by tools maintaining secure group data.
- **Integration role**:
  - Lets the test observe whether `newusers` tolerates/repairs partial group-shadow divergence during account updates.
- **Risks/observations**:
  - Missing `foo` in `gshadow` while present in `group` is a deliberate inconsistency candidate.
  - Different password markers (`*` vs `x`) may trigger path-specific behavior.
- **Study notes**:
  - Check test expectations for `gshadow` creation/update when a referenced group lacks shadow entry.

### `sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/passwd`

- **Purpose**: Primary account database fixture before running `newusers` update-shell scenario.
- **Important symbols/config**:
  - Format: `login:x:UID:GID:GECOS:home:shell`.
  - `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh` is the main target candidate:
    - Empty home field.
    - High UID/GID `65535`.
    - Initial shell `/bin/sh`.
  - Mix of service accounts and human-like account.
- **Dependencies**:
  - GIDs should resolve in `/etc/group`.
  - Password hashes/locks live in `/etc/shadow`.
- **Integration role**:
  - Core record `newusers` edits; this test likely validates in-place shell mutation for existing user while preserving other fields.
- **Risks/observations**:
  - Empty home for `foo` can reveal parser/serialization edge handling.
  - Uncommon max-like UID/GID can expose integer/validation bugs.
- **Study notes**:
  - Confirm whether only shell should change or if `newusers` normalizes other empty fields.

### `sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/shadow`

- **Purpose**: Secure password-aging fixture aligned with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - `foo:eKzSSVkXDoVUM:13906:0:99999:7:::` has an actual hash (DES-style length/pattern), unlike most locked service accounts (`*` or `!`).
  - `root::...` has empty password field.
- **Dependencies**:
  - Must map 1:1 to `/etc/passwd` usernames for robust account management.
- **Integration role**:
  - Ensures shell updates do not corrupt shadow credentials/aging metadata.
- **Risks/observations**:
  - Empty root password field and mixed lock markers (`*`, `!`, hash) are sensitive parsing cases.
  - If account update code rewrites records, preserving hash and aging columns exactly is critical.
- **Study notes**:
  - Verify test checks that `foo`’s hash/aging remain unchanged when only shell is updated.

