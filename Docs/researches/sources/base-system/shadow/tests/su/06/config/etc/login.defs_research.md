# Research: sources/base-system/shadow/tests/su/06/config/etc/login.defs

Source group: `group-006955-0051aa23f829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/06/config/etc/group`
- **Purpose:** Test fixture for NSS group database in `su` test case `06`; provides deterministic GID/name mapping and supplementary group universe.
- **Important symbols/config:** Standard system groups (`root`, `tty`, `sudo`, etc.) plus test-specific `myuser:x:424242:`; includes `nogroup:65534`.
- **Dependencies:** Parsed alongside `passwd` (primary GID references) and `gshadow` (shadowed group auth/admin metadata).
- **Integration role:** Lets `su`/related account lookups resolve group ownership and optional supplementary groups under a controlled `/etc` tree.
- **Risks:** `testsuite` user in `passwd` uses GID `424243` but no matching group entry exists here; likely intentional edge case, but can cause behavior differences across libc/PAM setups.
- **Study notes:** Group password field is uniformly `x` (shadowed-group style), so effective group-password semantics are expected to come from `gshadow`.

### `sources/base-system/shadow/tests/su/06/config/etc/gshadow`
- **Purpose:** Companion shadow group database fixture for the same `su` test.
- **Important symbols/config:** Mostly `*` in password field (non-usable/locked group passwords), but `crontab`, `Debian-exim`, `myuser` use `x`; no explicit admins or members (`::` tails).
- **Dependencies:** Must stay structurally aligned with `group` entries for consistent shadow-group resolution.
- **Integration role:** Exercises how tools handle group shadow passwords and empty admin/member lists in a minimal environment.
- **Risks:** Mixed `*`/`x` conventions may trigger parser/path differences depending on implementation assumptions.
- **Study notes:** Because member lists are empty everywhere, membership behavior in tests should come from primary/supplementary mappings elsewhere, not from gshadow member fields.

### `sources/base-system/shadow/tests/su/06/config/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow utilities (`su`, `login`, account tools), tuned to a Debian-like baseline.
- **Important symbols/config:**  
  - `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes` (audit/logging expectations).  
  - `SU_NAME su` (process name behavior for `su -`).  
  - `ENV_SUPATH` and `ENV_PATH` (root vs user PATH defaults).  
  - `TTYGROUP tty`, `TTYPERM 0600` (tty ownership/mode defaults).  
  - Password aging defaults (`PASS_MAX_DAYS 99999`, etc.), UID/GID allocation ranges, retries/timeouts.
- **Dependencies:** Interacts with PAM stack; file itself notes many options are PAM-obsoleted/overridden.
- **Integration role:** Provides deterministic defaults so `su` tests can validate behavior not delegated to PAM modules.
- **Risks:** Test expectations can drift if runtime PAM policy supersedes `login.defs` values differently across environments.
- **Study notes:** This file is broad, but `su`-critical knobs are mainly logging, PATH, console restrictions, and naming behavior.

### `sources/base-system/shadow/tests/su/06/config/etc/passwd`
- **Purpose:** Primary account database fixture for `su` scenario setup.
- **Important symbols/config:**  
  - `root` shell `/bin/bash`; `myuser` UID/GID `424242`; `testsuite` UID/GID `424243`.  
  - Many service/system accounts with non-login shells (`/bin/false` for `Debian-exim`).
- **Dependencies:** Password auth state is in `shadow`; group linkage depends on `group`/`gshadow`.
- **Integration role:** Defines which identities exist and their login shells/home/GID mappings during test execution.
- **Risks:** `testsuite` has empty passwd field and no corresponding `shadow` entry in provided fixture; behavior may vary by auth path and can intentionally test missing-shadow handling.
- **Study notes:** Presence of both normal and system users supports coverage of privileged vs unprivileged `su` paths.

### `sources/base-system/shadow/tests/su/06/config/etc/shadow`
- **Purpose:** Shadow password/aging fixture backing `passwd` accounts for authentication-related `su` behavior.
- **Important symbols/config:**  
  - `root` and `myuser` have MD5-crypt hashes (`$1$...`).  
  - Most service accounts use `*` (locked/unusable).  
  - `Debian-exim` uses `!` (explicitly locked).  
  - Aging fields mostly `:0:99999:7`.
- **Dependencies:** Must match usernames in `passwd` for complete auth records.
- **Integration role:** Controls which accounts can authenticate and how expiration/warn fields are interpreted in test flows.
- **Risks:** MD5-crypt is weak by modern standards; fine for fixtures but unsafe if reused outside tests. Missing `testsuite` shadow entry is a deliberate/edge condition candidate.
- **Study notes:** Distinguishing `*` vs `!` lock markers can matter in edge-case logic; worth checking what exact branch `su` test `06` asserts.

