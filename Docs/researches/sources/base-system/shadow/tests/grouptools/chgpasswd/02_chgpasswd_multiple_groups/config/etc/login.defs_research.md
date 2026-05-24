# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/02_chgpasswd_multiple_groups/config/etc/login.defs

Source group: `group-005660-b2499d190ada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for `chgpasswd` test `02_chgpasswd_multiple_groups`; defines many system groups plus `crontab` and `Debian-exim`.
- **Important symbols/config:**
  - Format: `group_name:x:GID:members`.
  - Most member lists are empty, so group membership changes in tests should be easy to detect.
  - Includes standard low GIDs (`0..102`) and `nogroup` (`65534`).
- **Dependencies:** Must stay consistent with `passwd` (primary GIDs) and `gshadow` (same group names).
- **Integration role:** Input state consumed by group-management tools under test; likely copied into an isolated test root.
- **Risks:** Any name/GID mismatch with `gshadow` or `passwd` can cause tool failures unrelated to target behavior.
- **Study notes:** Useful for validating whether test exercises membership updates vs. password field updates only.

### `config/etc/gshadow`
- **Purpose:** Shadow-group counterpart to `group` fixture for secure group password/admin/member metadata.
- **Important symbols/config:**
  - Format: `group:password:admins:members`.
  - Most groups use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty throughout.
- **Dependencies:** Must have one entry per group in `group`; `chgpasswd` behavior depends on both files in shadow-utils setups.
- **Integration role:** Lets tests verify `chgpasswd` updates across multiple groups while preserving locked/admin/member semantics.
- **Risks:** Divergence from `group` entries can trigger parsing/sync errors and mask real test intent.
- **Study notes:** Contrast `*` vs `x` handling when reviewing expected outcomes in multi-group password updates.

### `config/etc/login.defs`
- **Purpose:** Global shadow/login policy fixture used by tools during test execution.
- **Important symbols/config:**
  - `ENCRYPT_METHOD DES` (explicitly legacy hashing choice).
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - ID allocation bounds: `UID_MIN 1000`, `GID_MIN 100`.
  - Logging/security toggles like `SYSLOG_SU_ENAB yes`, `FAILLOG_ENAB yes`.
- **Dependencies:** Read by shadow utilities (including group/password tools) for defaults/policy interpretation.
- **Integration role:** Stabilizes tool behavior so tests are deterministic across environments.
- **Risks:** Legacy `DES` may produce behavior/security characteristics unlike modern defaults; can hide portability issues if host expectations differ.
- **Study notes:** In this test context, `ENCRYPT_METHOD` is the most likely setting to affect `chgpasswd` output format.

### `config/etc/passwd`
- **Purpose:** User account fixture aligned to system-style Debian accounts.
- **Important symbols/config:**
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Includes service users (`daemon`, `www-data`, `Debian-exim`) and `nobody`.
  - Primary GIDs map into `group` entries (e.g., `games`→`60`, `Debian-exim`→`102`).
- **Dependencies:** Must align with `group` GIDs and `shadow` usernames.
- **Integration role:** Provides account namespace against which group password/group membership operations are evaluated.
- **Risks:** Missing user/group alignment can cause false negatives in group-tool tests.
- **Study notes:** No regular human users besides `root`; test likely focuses on system-account-safe transformations.

### `config/etc/shadow`
- **Purpose:** Shadow password fixture for user accounts.
- **Important symbols/config:**
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual MD5-crypt-style hash (`$1$...`); many others are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields mostly uniform (`0:99999:7` after `lastchg`).
- **Dependencies:** Must match usernames from `passwd`; password-policy interpretation may depend on `login.defs`.
- **Integration role:** Completes NSS/shadow dataset so password/group utilities run in realistic conditions.
- **Risks:** Mixed lock markers (`*` vs `!`) can affect tool behavior paths; unexpected in-place edits could spill into unrelated assertions.
- **Study notes:** If `chgpasswd` touches user-shadow in this scenario, that would be a strong signal of unintended side effects.

