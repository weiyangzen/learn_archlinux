# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/gshadow

Source group: `group-007603-e71b9b5578ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `chpasswd` PAM test case; defines group namespace and GID map used by account records.
- **Important symbols/configuration:**
  - System groups with canonical low GIDs (`root:0`, `daemon:1`, …).
  - Security-relevant groups present: `sudo:27`, `shadow:42`, `utmp:43`, `plugdev:46`.
  - Includes distro-specific service groups (`crontab:101`, `Debian-exim:102`).
  - Group password field is uniformly `x` (shadowed group secrets).
- **Dependencies:** Must stay aligned with [`config/etc/gshadow`](sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/gshadow) by group name/order semantics, and with [`config/etc/passwd`](sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/passwd) via primary GIDs.
- **Integration role:** Supplies group resolution context when PAM/account tools process user/password updates.
- **Risks:** Any name/GID mismatch with `passwd` or missing peer entry in `gshadow` can cause account/group lookup or permission-model inconsistencies in tests.
- **Study notes:** Verify special groups used by test tooling (`shadow`, `sudo`, `crontab`) are intentional and not inherited noise.

### `config/etc/gshadow`
- **Purpose:** Secure group database companion to `/etc/group` for the same fixture.
- **Important symbols/configuration:**
  - Most entries use `*` in password field (group login effectively disabled).
  - `crontab` and `Debian-exim` use `x` instead of `*`, which is notable relative to other entries.
  - Admin/member fields are empty (`::`) throughout.
- **Dependencies:** One-to-one group-name correspondence expected with [`config/etc/group`](sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/group).
- **Integration role:** Ensures group-auth metadata exists so PAM/group-aware tools run in a realistic shadowed environment.
- **Risks:** Non-uniform password markers (`*` vs `x`) may affect parser behavior in edge-path tests if code distinguishes disabled vs shadow-indirect semantics.
- **Study notes:** Confirm whether `x` entries are deliberate test coverage for parser tolerance or just copied distro defaults.

### `config/etc/passwd`
- **Purpose:** User account identity fixture (`uid/gid/home/shell`) for the encrypted-password `chpasswd` test.
- **Important symbols/configuration:**
  - Password field is `x` for all users (actual secrets in `shadow`).
  - Mostly system/service users; no normal interactive user besides `root`.
  - `Debian-exim` is non-login (`/bin/false`), many others use `/bin/sh`.
  - `nobody` mapped to UID/GID `65534`.
- **Dependencies:** Primary GIDs must exist in [`config/etc/group`](sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/group); password state delegated to [`config/etc/shadow`](sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/shadow).
- **Integration role:** Provides account targets against which `chpasswd`/PAM resolves users before applying password changes.
- **Risks:** Missing intended test user entries would make `chpasswd` updates no-op/fail; shell/home defaults may influence ancillary PAM modules in broader integration tests.
- **Study notes:** Check which username the test actually updates; this file currently suggests service-account-heavy, root-centric scenarios.

### `config/etc/shadow`
- **Purpose:** Password hash and aging-policy fixture backing `/etc/passwd` for encrypted-password handling tests.
- **Important symbols/configuration:**
  - `root` has an explicit hash: `$1$...` (MD5-crypt format marker `$1$`).
  - Most other accounts are locked with `*`; `Debian-exim` uses `!` (also locked, distinct marker).
  - Aging fields mostly `min=0`, `max=99999`, `warn=7`; last-change values `12977/12991`.
- **Dependencies:** Usernames must match [`config/etc/passwd`](sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/passwd); PAM `chpasswd` behavior depends on these hash/lock markers.
- **Integration role:** Core state for validating whether `chpasswd` correctly accepts/writes encrypted passwords under PAM.
- **Risks:** MD5-crypt is intentionally weak/legacy; acceptable for fixture realism but unsafe for production assumptions. Mixed lock markers (`*` vs `!`) may produce branch-specific behavior.
- **Study notes:** For this test family, track whether expected output preserves hash format vs re-hashing, and whether lock-state semantics are preserved for untouched accounts.

