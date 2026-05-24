# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/01_chgpasswd_invalid_group/config/etc/login.defs

Source group: `group-005657-62713c3bb999`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for `chgpasswd` invalid-group test. Defines the set of valid group names/GIDs the tool is allowed to update.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; includes many system groups plus `crontab` (101) and `Debian-exim` (102). No explicit member lists are populated.
- **Dependencies:** Must stay consistent with `config/etc/gshadow` (same group names) and with primary GIDs referenced in `config/etc/passwd`.
- **Integration role:** `chgpasswd` group lookup resolves against this file; test likely feeds at least one non-existent group to trigger failure path.
- **Risks:** Any accidental addition of the “invalid” test group name here would invalidate the negative test. Mismatch with `gshadow` can shift failure mode away from “invalid group.”
- **Study notes:** Treat this as the authoritative group-name universe for this test case.

### `config/etc/gshadow`
- **Purpose:** Secure group database companion fixture for group password/admin/member metadata.
- **Important symbols/config:** `/etc/gshadow` format `group:passwd:admins:members`; mostly `*` (locked/no usable group password), with `x` used for `crontab` and `Debian-exim`.
- **Dependencies:** Name set should mirror `config/etc/group`; `chgpasswd` may touch this file when setting encrypted or cleartext group passwords depending on mode/options.
- **Integration role:** Ensures the test environment exercises real shadow-group update paths, not just legacy `/etc/group` behavior.
- **Risks:** Inconsistent entries (missing group, different ordering) can cause errors unrelated to invalid input group existence.
- **Study notes:** The `*`/`x` markers are security-state placeholders, not plaintext credentials.

### `config/etc/login.defs`
- **Purpose:** Global shadow suite behavior/config fixture; provides defaults used by account/group tools during tests.
- **Important symbols/config:** `ENCRYPT_METHOD DES`, `GID_MIN 100`, `GID_MAX 60000`, logging toggles, password-aging defaults, and path/env defaults.
- **Dependencies:** Parsed by shadow utilities at runtime; interacts indirectly with `chgpasswd` behavior when password handling or defaults are consulted.
- **Integration role:** Stabilizes test execution by pinning policy/config expectations in an isolated test root.
- **Risks:** `ENCRYPT_METHOD DES` is intentionally legacy/weak for determinism; changing this may alter expected hashes or behavior in related tests.
- **Study notes:** Large portions are PAM-obsoleted comments; only active key-value lines matter for runtime semantics.

### `config/etc/passwd`
- **Purpose:** User account fixture used to provide a coherent NSS-style environment for tooling under test.
- **Important symbols/config:** `/etc/passwd` format `user:x:UID:GID:gecos:home:shell`; mostly system/service users, no normal interactive users.
- **Dependencies:** Primary GIDs must exist in `config/etc/group`; password placeholders correspond to real secrets/locks in `config/etc/shadow`.
- **Integration role:** Supports utilities that expect complete account databases even when test focus is group password updates.
- **Risks:** GID mismatches can produce unrelated account/group consistency failures and obscure the invalid-group assertion.
- **Study notes:** `Debian-exim` uses `/bin/false`; many accounts are non-login service identities.

### `config/etc/shadow`
- **Purpose:** Secure user password/aging fixture complementing `config/etc/passwd`.
- **Important symbols/config:** `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most others `*` (locked), `Debian-exim` uses `!` (disabled login).
- **Dependencies:** Username set should align exactly with `config/etc/passwd`.
- **Integration role:** Maintains realistic shadow-enabled environment so group-tool tests run under normal shadow stack assumptions.
- **Risks:** User/shadow drift causes parse or lookup errors that can mask group-specific failures.
- **Study notes:** Although `chgpasswd` targets groups, this file is part of the minimal consistent auth database fixture needed by the shadow test harness.

