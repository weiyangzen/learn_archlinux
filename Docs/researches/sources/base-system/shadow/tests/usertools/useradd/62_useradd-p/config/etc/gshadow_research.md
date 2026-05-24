# Research: sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/gshadow

Source group: `group-007942-07d21f5a431d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `useradd` test case (`62_useradd-p`), representing pre-existing system and service groups before the test mutates account data.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:GID:members`.
  - Password placeholder is consistently `x` (group secret data expected elsewhere, typically `gshadow`).
  - Includes canonical low-numbered system groups plus Debian-style service groups (`www-data`, `Debian-exim`, `crontab`).
  - Notable IDs: `users`=`100`, `nogroup`=`65534`.
- **Dependencies**:
  - Must align with `/etc/gshadow` by group name.
  - GIDs are referenced by users in `/etc/passwd` (primary group mapping).
- **Integration role in test**:
  - Provides deterministic group namespace so `useradd -p` behavior can be validated without unrelated group-resolution noise.
- **Risks/edge cases**:
  - Fixture is distro-specific (Debian-like), so assumptions may not generalize to non-Debian defaults.
  - Empty member lists everywhere may hide bugs related to supplementary-group membership updates.
- **Study notes**:
  - Compare this file with post-test output to verify whether `-p` flow incorrectly alters group files (it generally should not).

### FILE: `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture corresponding to the same pre-test state.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Most entries use `*` in password field (group login disabled/no valid group password).
  - Two entries (`crontab`, `Debian-exim`) use `x` instead of `*`, which is atypical and likely intentional fixture variance.
- **Dependencies**:
  - One-to-one name synchronization with `/etc/group` is required.
  - Group management tools (`groupadd/groupmod/useradd` internals) expect consistent pair updates across `group` and `gshadow`.
- **Integration role in test**:
  - Ensures `useradd -p` operations are tested in an environment where secure group metadata exists and must remain coherent.
- **Risks/edge cases**:
  - Non-uniform password markers (`*` vs `x`) can expose parser/normalization assumptions.
  - Any name mismatch vs `/etc/group` would break account-tool behavior; this fixture currently appears aligned.
- **Study notes**:
  - Verify whether test assertions check preservation of these exact second-field values; they may be sentinel data.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/passwd`

- **Purpose**: Baseline public account database fixture for pre-existing users.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - `x` placeholder indicates shadow passwords are stored in `/etc/shadow`.
  - Contains root/system/service users plus `nobody` (`65534`) and `Debian-exim` (`102`).
  - Shell choices include `/bin/sh`, `/bin/false`, and `/bin/sync` for locked/service semantics.
- **Dependencies**:
  - Usernames must match `/etc/shadow`.
  - GIDs must exist in `/etc/group`.
- **Integration role in test**:
  - Serves as known initial identity set against which `useradd -p` adds or modifies one target account.
- **Risks/edge cases**:
  - Sparse/legacy-style service accounts may not reflect modern distro defaults.
  - No regular human user entries, so interactions with existing non-system UIDs are not exercised.
- **Study notes**:
  - In `useradd -p` tests, passwd file usually changes minimally (new row + UID/GID allocation); password material should be validated in `shadow`, not here.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/shadow`

- **Purpose**: Baseline secure password-aging fixture used to validate password-related effects of `useradd -p`.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - Root has an MD5-crypt hash (`$1$...`), others mostly `*` (no valid password), `Debian-exim` is `!` (locked).
  - Aging values are consistent (`min=0`, `max=99999`, `warn=7`) with historical defaults.
  - `lastchg` values (`12977`, `12991`) are day counts since epoch.
- **Dependencies**:
  - Must remain name-synchronized with `/etc/passwd`.
  - `useradd -p` specifically writes password field here for the created user, so this is a primary assertion target.
- **Integration role in test**:
  - Central artifact for verifying `-p` behavior (does tool store provided hash as-is, and does it avoid unintended modifications to other users?).
- **Risks/edge cases**:
  - MD5 hash for root is insecure by modern standards, but acceptable as test fixture data.
  - If test passes plaintext to `-p`, behavior can be surprising/insecure; fixture alone does not indicate invocation details.
- **Study notes**:
  - For this case, diffing pre/post `shadow` is likely the most informative check; focus on password field and aging defaults for the newly added account.

