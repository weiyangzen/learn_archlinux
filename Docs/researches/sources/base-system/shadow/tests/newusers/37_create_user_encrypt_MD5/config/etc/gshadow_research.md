# Research: sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/config/etc/gshadow

Source group: `group-006737-700fe0621816`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `newusers` MD5 test case; defines pre-existing groups before account creation/modification.
- **Important symbols/config**:
  - Standard group schema: `name:passwd_placeholder:gid:members`.
  - Mostly system groups with fixed low GIDs (`0..102` plus `65534`).
  - `users:x:100:` and `nogroup:x:65534:` establish non-system/default-style groups.
- **Dependencies**:
  - Must stay coherent with `/etc/passwd` primary GIDs.
  - Paired with `/etc/gshadow` entries for same group names.
- **Integration role**:
  - Input state consumed by `newusers` during test execution; validates group resolution and non-destructive updates.
- **Risks**:
  - UID/GID assumptions are distro-specific; fixture drift can break portability.
  - Missing/extra group entries versus `gshadow` can cause parser or consistency failures.
- **Study notes**:
  - Cross-check that every primary GID in `passwd` exists here.
  - `x` indicates encrypted group password data is expected in `gshadow` (or unavailable/locked semantics by tooling).

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/config/etc/gshadow`
- **Purpose**: Secure-group counterpart fixture for `/etc/group` in same MD5 test scenario.
- **Important symbols/config**:
  - Schema: `group:password:admins:members`.
  - Most entries use `*` (non-usable/locked group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Name-level 1:1 coupling with `/etc/group`.
  - Interpreted by shadow utilities handling group password/admin metadata.
- **Integration role**:
  - Ensures `newusers` runs in an environment with complete group + gshadow state, not just plain `/etc/group`.
- **Risks**:
  - Divergence from `/etc/group` names can trigger integrity issues.
  - Semantics of `*` vs `x` may vary across tooling expectations.
- **Study notes**:
  - Empty admin/member fields reflect no delegated group admins/members in baseline.
  - This file is mostly a lock-state fixture rather than active group-password logic.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/config/etc/passwd`
- **Purpose**: Baseline account database for the test, prior to `newusers` operations.
- **Important symbols/config**:
  - Schema: `user:passwd_placeholder:uid:gid:gecos:home:shell`.
  - Only system/service users are present; no regular interactive users.
  - `x` placeholders indicate actual password hashes are in `/etc/shadow`.
  - `Debian-exim` uses `/bin/false` (non-login service account pattern).
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password/auth state delegated to `/etc/shadow`.
- **Integration role**:
  - Starting identity set against which `newusers` adds/updates users and assigns UIDs/GIDs.
- **Risks**:
  - Hard-coded UIDs/GIDs can conflict with expectations if test harness assumes different distro defaults.
  - Shell/home defaults influence whether created users are considered login-capable.
- **Study notes**:
  - `nobody` uses UID/GID `65534`, aligned with `nogroup`.
  - No pre-existing normal users helps isolate behavior of the user-creation path.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/config/etc/shadow`
- **Purpose**: Secure password/aging fixture paired with `/etc/passwd` for MD5-oriented `newusers` test.
- **Important symbols/config**:
  - Schema: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service users are locked (`*`), `Debian-exim` is locked with `!`.
  - `root` has empty hash field (`root::...`) in this fixture.
  - Aging values (`12977`, `12991`, `0`, `99999`, `7`) provide consistent policy baseline.
- **Dependencies**:
  - Must align by username with `/etc/passwd`.
  - Consumed by shadow/libcrypt stack during password updates (including MD5 hashing behavior under test).
- **Integration role**:
  - Verifies `newusers` can write password hashes and aging metadata from a realistic preloaded shadow file.
- **Risks**:
  - Empty root hash is intentionally insecure in real systems; safe only as test data.
  - Hash-lock marker handling (`*` vs `!`) can differ across code paths if not normalized.
- **Study notes**:
  - Key test focus is likely on how new entries/hashes are generated, not these baseline hashes.
  - Date fields are day counts since epoch; fixed values improve deterministic test behavior.

