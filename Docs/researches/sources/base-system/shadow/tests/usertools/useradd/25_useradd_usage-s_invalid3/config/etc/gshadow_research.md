# Research: sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/gshadow

Source group: `group-007794-212fbb78382a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test case (path suggests invalid `-s` usage scenario), providing deterministic group database state.
- **Important symbols/config:** Standard 4-field format `name:password:GID:members`; mostly system groups with fixed low GIDs, plus `users` (100), `crontab` (101), `Debian-exim` (102), and `nogroup` (65534).
- **Dependencies:** Must stay aligned with `gshadow` (same group names) and with `passwd` primary GIDs for accounts (e.g., `www-data:33`, `backup:34`, `Debian-exim:102`).
- **Integration role:** Input to NSS/group parsing during test execution; helps verify `useradd` behavior without host contamination.
- **Risks:** Any accidental GID/name mismatch with `passwd` or `gshadow` can cause failures unrelated to the `useradd -s` behavior under test.
- **Study notes:** No explicit supplementary members are listed, so tests focus on base group existence/mapping rather than membership expansion.

### `sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`, enabling tests to run with shadow-group support present.
- **Important symbols/config:** 4-field format `name:passwd:admins:members`; most groups use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Entry set should mirror `/etc/group` one-to-one for consistent group lookup behavior.
- **Integration role:** Ensures `useradd` and related utilities can operate in environments where gshadow is expected.
- **Risks:** Divergence from `/etc/group` (missing/extra names) can trigger parsing or update-path errors that mask target test assertions.
- **Study notes:** Empty admins/members across file indicates fixture is about structural validity, not privileged group admin flows.

### `sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/passwd`
- **Purpose:** Baseline account database fixture for the test sandbox.
- **Important symbols/config:** Standard 7-field format `name:passwd:UID:GID:GECOS:home:shell`; includes root/system accounts and service users (`www-data`, `Debian-exim`), with `nobody` at UID/GID 65534.
- **Dependencies:** Must align with `/etc/group` for primary GID mapping and with `/etc/shadow` for password-aging records.
- **Integration role:** Primary identity source used by `useradd` when checking UID/GID occupancy, naming conflicts, and default account-space behavior.
- **Risks:** Inconsistent UID/GID or missing shadow peer entries can produce false negatives/positives in user-management tests.
- **Study notes:** Shells vary (`/bin/sh`, `/bin/false`, `/bin/bash`), useful context for a case targeting shell-option validation.

### `sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/shadow`
- **Purpose:** Password/aging fixture paired with `passwd`, giving realistic locked/system account states.
- **Important symbols/config:** 9-field format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most system accounts use `*`, `Debian-exim` uses `!`, root has a legacy `$1$...` hash.
- **Dependencies:** Username set should match `/etc/passwd` exactly for shadow-enabled account operations.
- **Integration role:** Allows `useradd`-adjacent code paths that touch shadow policy or account creation defaults to run predictably.
- **Risks:** Missing shadow entries or malformed aging fields can fail tests before reaching the intended invalid-`-s` usage checks.
- **Study notes:** Aging values are uniform for non-root accounts, suggesting fixture stability is prioritized over password-policy variance.

