# Research: sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/config/etc/gshadow

Source group: `group-006851-c33dc1766d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `passwd -l root` test case; defines group names, GIDs, and member lists before account lock operation.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - `root:x:0:` is the primary admin group expected by `root` in `/etc/passwd`.
  - `foo:x:1000:` aligns with test user `foo` (UID/GID 1000).
  - `nogroup:x:65534:` maps to unprivileged accounts (used by `nobody` in `/etc/passwd` via GID 65534).
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` primary GID fields.
  - Consumed by NSS/libc group resolution and shadow suite tools.
- **Integration role**:
  - Mostly control data; not the direct target of `passwd -l`, but required for a realistic account database.
- **Risks**:
  - Any GID mismatch vs `/etc/passwd` can cause unrelated lookup/login failures and invalidate test intent.
- **Study notes**:
  - Expect no changes to this file after `passwd -l root`; test should isolate lock behavior to shadow password state.

---

### FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/config/etc/gshadow`

- **Purpose**: Secure-group companion fixture to `/etc/group`, used by shadow-aware group tools.
- **Important symbols/config**:
  - Format: `group_name:encrypted_passwd:admins:members`.
  - Most entries are `*` (group password disabled).
  - `crontab:x::` and `Debian-exim:x::` are notable exceptions using `x`.
- **Dependencies**:
  - Name alignment with `/etc/group` is required.
  - Used by group management utilities from shadow package.
- **Integration role**:
  - Ancillary fixture for full `/etc` consistency in test environment.
- **Risks**:
  - Divergence from `/etc/group` names can produce tool errors or side effects unrelated to root password locking.
- **Study notes**:
  - For this test, gshadow should remain unchanged; lock operation is user-password focused.

---

### FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/config/etc/passwd`

- **Purpose**: Account identity fixture (`UID/GID/shell/home`) for root-lock scenario.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - `root:x:0:0:...:/bin/bash` defines lock target account identity.
  - System/service users mostly use `/bin/sh` or `/bin/false`.
  - `foo:x:1000:1000:::/bin/false` provides non-root regular account baseline.
- **Dependencies**:
  - GIDs must resolve via `/etc/group`.
  - Password auth state delegated to `/etc/shadow` (`x` marker).
- **Integration role**:
  - Provides account metadata while `/etc/shadow` carries lockable credential state.
- **Risks**:
  - Shell/home misconfiguration could affect auth/login behavior and confound passwd test outcomes.
- **Study notes**:
  - `passwd -l root` should not alter UID/GID/shell fields here; any change would indicate broader unintended mutation.

---

### FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/config/etc/shadow`

- **Purpose**: Primary credential-state fixture and **direct target** for `passwd -l root`.
- **Important symbols/config**:
  - Format: `user:password_hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root:$1$...` indicates root initially has an active hash (MD5 crypt prefix `$1$`).
  - Many system accounts use `*` (non-login), `Debian-exim:!` already locked.
  - `foo:$1$...` is another active-password account for control comparison.
- **Dependencies**:
  - Tied to `/etc/passwd` usernames.
  - Read/written by `passwd` and shadow library logic.
- **Integration role**:
  - Validates that lock operation modifies only root’s password field (typically prefixing with `!`).
- **Risks**:
  - Weak hash type (`$1$`, MD5 crypt) is legacy; okay for fixture but security-weak in real systems.
  - If test assertions are too loose, they may miss accidental changes to aging fields.
- **Study notes**:
  - Key expected post-action delta: root password token transitions from active hash to locked form; aging metadata should stay stable unless tool behavior explicitly updates it.

