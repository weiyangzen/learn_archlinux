# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/05_chpasswd-e/gshadow

Source group: `group-005134-acd69a95aee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/05_chpasswd-e/group`
- **Purpose:** Test fixture for `/etc/group` in the `chpasswd -e` scenario under `login.defs_DES`.
- **Important symbols/config:** Standard `name:x:GID:members` entries; mostly system groups with fixed low GIDs plus `users` (100), `nogroup` (65534), and Debian-specific groups (`crontab`, `Debian-exim`).
- **Dependencies:** Paired with `gshadow`, `passwd`, and `shadow` fixtures to form a coherent account database snapshot.
- **Integration role:** Provides group namespace/GID mapping while password updates are tested; likely required so account tools run against a realistic base-system layout.
- **Risks:** Dataset is distro-flavored (Debian naming/IDs) and may not represent other defaults; some entries have empty member lists only, so membership edge-cases are not exercised.
- **Study notes:** Treat as baseline identity metadata, not the primary password-change target for this case.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/05_chpasswd-e/gshadow`
- **Purpose:** Companion fixture for `/etc/gshadow`.
- **Important symbols/config:** Format `name:passwd:admins:members`; mostly `*` (locked/no usable group password), with `x` used for `crontab` and `Debian-exim`.
- **Dependencies:** Must align by group names with `group` file.
- **Integration role:** Ensures shadow-group side exists during test execution, preventing failures from missing auxiliary auth/group state.
- **Risks:** `x` in gshadow password field is unusual in many environments and could be parser-sensitive across implementations.
- **Study notes:** This file is mostly structural for test completeness rather than active `chpasswd` behavior.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/05_chpasswd-e/passwd`
- **Purpose:** Fixture for `/etc/passwd` account records.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; password field is `x` (shadow-backed). Includes typical system users plus `nobody` and `Debian-exim`.
- **Dependencies:** Must match corresponding accounts in `shadow`; UID/GID relationships depend on `group`.
- **Integration role:** Supplies account presence and metadata so `chpasswd` can resolve target users while updating shadow passwords.
- **Risks:** Partial/incomplete account universe versus `group` (not every group has a user, and vice versa) may hide strict consistency issues.
- **Study notes:** Shells (`/bin/false`, `/bin/sh`, etc.) and homes indicate service-account realism but are likely irrelevant to password-hash update assertions.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/05_chpasswd-e/shadow`
- **Purpose:** Core fixture for `/etc/shadow`, the main artifact affected by `chpasswd -e`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.  
  - `root` has an existing `$1$...` hash (MD5-crypt format marker).  
  - Most service users are `*` (locked).  
  - `Debian-exim` is `!` (disabled).  
  - `nobody:test:@TODAY@:...` uses `@TODAY@` placeholder for date substitution by test harness.
- **Dependencies:** Tied to `passwd` usernames; affected by `login.defs` policy and `chpasswd` behavior.
- **Integration role:** Primary verification surface for whether `chpasswd -e` accepts pre-encrypted input without re-hashing (especially relevant in a `login.defs_DES` test path).
- **Risks:** Placeholder substitution failure (`@TODAY@`) will break parsing/assertions; mixed hash/lock markers can cause brittle expectations if parser semantics differ.
- **Study notes:** This file likely contains the key expected-before/after state for the test’s crypt-method logic.

