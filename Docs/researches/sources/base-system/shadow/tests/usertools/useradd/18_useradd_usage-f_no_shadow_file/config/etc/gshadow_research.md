# Research: sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/gshadow

Source group: `group-007766-d1a690e90d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test case; defines existing system and service groups before test actions.
- **Important symbols/config:** Classic `name:x:GID:members` format; notable low/system GIDs (`0` root, `42` shadow, `100` users, `65534` nogroup), plus service groups like `www-data`, `crontab`, `Debian-exim`.
- **Dependencies:** Paired with `passwd` (primary GID references) and `gshadow` (group password/admin/member metadata).
- **Integration role:** Provides deterministic group namespace so `useradd` behavior (group selection/collision/defaults) can be asserted.
- **Risks:** Fixture drift if expected GID assignments differ across environments; empty member lists may hide membership-related edge cases.
- **Study notes:** Check consistency of GIDs against `passwd` users and whether test logic assumes Debian-style group inventory.

### `sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group`.
- **Important symbols/config:** `name:password:admins:members`; most groups use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must stay aligned line-by-line by group name with `/etc/group`.
- **Integration role:** Lets test environment include/omit gshadow semantics while exercising `useradd` handling around shadow-related files.
- **Risks:** `x` vs `*` semantics can subtly affect parser/validation paths; mismatch with `/etc/group` would create non-representative failures.
- **Study notes:** Verify whether the tested code path reads/writes `gshadow` at all in this scenario, or only validates its presence/absence.

### `sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/passwd`
- **Purpose:** Baseline account database fixture consumed by `useradd` tests.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; mostly system/service accounts, `nobody` at `65534`, `Debian-exim` with `/bin/false`.
- **Dependencies:** References group GIDs defined in `/etc/group`; password placeholder `x` delegates real auth data to `/etc/shadow`.
- **Integration role:** Establishes preexisting UID/GID space and account names to test creation behavior, collisions, and defaults.
- **Risks:** Sparse user set may not cover high-UID or regular-login-user paths; fixed UIDs can conflict with assumptions in portability tests.
- **Study notes:** Confirm test assertions around next-UID selection and default shell/home behavior against this specific fixture state.

### `sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture corresponding to `passwd` entries.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-crypt hash (`$1$...`), most others `*` (locked), `Debian-exim` uses `!`.
- **Dependencies:** Must match usernames in `/etc/passwd`; interacts with `useradd` logic when shadow handling is enabled/disabled.
- **Integration role:** Enables tests to simulate systems with shadow data and verify behavior when shadow file handling is altered (as implied by test name).
- **Risks:** Real-looking hash in fixture can trigger policy/security concerns in downstream reuse; aging fields are old fixed day counts and may affect date-sensitive checks.
- **Study notes:** For this test case, confirm whether `/etc/shadow` is intentionally removed/ignored during execution versus just seeded in config.

