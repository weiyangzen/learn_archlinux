# Research: sources/base-system/shadow/tests/passwd/10_passwd_-d_root/config/etc/gshadow

Source group: `group-006863-aa0de31bedfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/10_passwd_-d_root/config/etc/group`
- **Purpose:** Fixture `/etc/group` for test case `passwd -d root`; supplies baseline group database during passwd/shadow mutation tests.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with Debian-like GID layout.
  - `foo:x:1000:` aligns with test user `foo` primary group.
  - Group password field is mostly `x` (use `/etc/gshadow` for secure group secrets).
- **Dependencies:** Parsed with `/etc/gshadow`; indirectly tied to `/etc/passwd` via users’ primary GIDs.
- **Integration role:** Ensures account/group namespace is realistic so `passwd` operations run in a near-system context, not a minimal synthetic file.
- **Risks:** Drift with `gshadow` entries or `passwd` GID mappings can cause test behavior unrelated to `passwd -d` logic.
- **Study notes:** Verify one-to-one group name coverage against `gshadow` and check that GID 1000 (`foo`) matches passwd fixture.

### `sources/base-system/shadow/tests/passwd/10_passwd_-d_root/config/etc/gshadow`
- **Purpose:** Secure group shadow fixture complementing `/etc/group`.
- **Important symbols/config:**
  - Format `group:password:admins:members`.
  - Most entries are `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, distinct from most groups.
- **Dependencies:** Must stay synchronized with `/etc/group` group names; consumed by shadow tools handling group auth/admin metadata.
- **Integration role:** Provides full NSS-style group security files so passwd test harness runs with expected file set.
- **Risks:** Name mismatch or missing entries vs `/etc/group` can trigger parser or consistency failures that mask root-password-delete behavior.
- **Study notes:** Confirm every group in `/etc/group` exists here (including `foo`) and note unusual `x` vs `*` semantics for select groups.

### `sources/base-system/shadow/tests/passwd/10_passwd_-d_root/config/etc/passwd`
- **Purpose:** Fixture `/etc/passwd` account database for the test environment.
- **Important symbols/config:**
  - `root:x:0:0:...:/bin/bash` uses shadow (`x`) for password storage.
  - Includes common system/service users and test user `foo:x:1000:1000:::/bin/false`.
  - `Debian-exim` and `foo` have non-login shells (`/bin/false`), useful for realistic service/test accounts.
- **Dependencies:** Password material is in `/etc/shadow`; primary GIDs should map to `/etc/group`.
- **Integration role:** Acts as stable account identity layer while `passwd -d root` should mutate root credential state in shadow, not identity fields here.
- **Risks:** UID/GID or shell/home anomalies could affect command behavior if test scripts do login/account validation beyond password deletion.
- **Study notes:** Focus on root and foo rows; root uses shadow indirection, so expected mutation target is `/etc/shadow` root password field.

### `sources/base-system/shadow/tests/passwd/10_passwd_-d_root/config/etc/shadow`
- **Purpose:** Core credential fixture; primary target for `passwd -d root`.
- **Important symbols/config:**
  - `root:$1$...:12991:0:99999:7:::` has an MD5-crypt hash (`$1$`), aging/min/max/warn fields populated.
  - Many system accounts use `*` (locked), `Debian-exim` uses `!`, `foo` uses `!$1$...` (hash prefixed with lock marker).
  - Field schema matches standard shadow format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- **Dependencies:** Linked to `/etc/passwd` by username; interpreted by shadow-utils `passwd`.
- **Integration role:** Encodes pre-operation root password state so test can verify deletion behavior (typically clearing/removing root hash field).
- **Risks:** If test assumptions expect different hash algorithm or lock marker semantics, result assertions may be brittle across distro/tool versions.
- **Study notes:** Root line is the critical assertion point before/after run; compare specifically field 2 (password hash) and preserve aging fields unless test states otherwise.

