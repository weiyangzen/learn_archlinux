# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/gshadow

Source group: `group-007567-8c56e373f9b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `chpasswd` + PAM test environment.
- **Important symbols/config:** Standard `name:x:GID:members` entries; mostly system groups with fixed Debian-like GIDs; no explicit members listed; includes `nogroup` (`65534`), `crontab` (`101`), `Debian-exim` (`102`).
- **Dependencies:** Must stay consistent with `/etc/gshadow` group-name coverage and with primary GIDs referenced by `/etc/passwd`.
- **Integration role:** Provides group namespace for accounts in the test root so PAM/user tools resolve UID↔GID mappings correctly.
- **Risks:** Any group name/GID mismatch vs `passwd` or `gshadow` can cause misleading failures unrelated to the intended `no_shadow_file` scenario.
- **Study notes:** Verify test harness behavior around missing/removed `shadow` file separately; this file itself looks like a baseline, not the fault injection point.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same test root.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** Should mirror `/etc/group` group names one-for-one for deterministic tool behavior.
- **Integration role:** Lets PAM/shadow-aware tools operate with a complete group security database during test setup/execution.
- **Risks:** Divergence from `/etc/group` may trigger integrity checks or unexpected tool fallback behavior, obscuring the target test condition.
- **Study notes:** The mixed `*` vs `x` password fields may be intentional legacy-fixture variance; confirm whether assertions rely on exact field values.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/passwd`
- **Purpose:** Account database fixture used by `chpasswd` test cases.
- **Important symbols/config:** Format `user:passwd:UID:GID:gecos:home:shell`; most users use `x` (expect shadow lookup), but `lp:bar` and `nobody:foo` contain inline password strings; includes service accounts and non-login shell for `Debian-exim`.
- **Dependencies:** UID/GID fields must map to `/etc/group`; password handling behavior depends on presence/absence/state of `/etc/shadow` and PAM policy.
- **Integration role:** Primary input set for target users whose password updates/auth behavior are exercised by `chpasswd`.
- **Risks:** Mixed inline-password and `x` entries can change fallback paths when shadow data is absent, making results sensitive to parser/toolchain semantics.
- **Study notes:** For this scenario, focus on how `chpasswd` treats users with `x` vs direct passwd-field hashes/plaintext when shadow is unavailable.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/shadow`
- **Purpose:** Shadow password database fixture paired with `passwd`.
- **Important symbols/config:** Standard 9-field shadow records; `root` has an MD5-style hash (`$1$...`), most system users are locked with `*`, `Debian-exim` is `!` (disabled login), aging fields are populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies:** Usernames must align with `/etc/passwd` entries that use `x`; PAM and shadow libraries depend on this for secure password resolution.
- **Integration role:** Baseline secure-password source likely used before/after the test manipulates shadow-file presence in the `no_shadow_file` case.
- **Risks:** If this file is unexpectedly present during a “no shadow file” assertion, test intent can be invalidated; stale hash/aging values can also affect auth-path outcomes.
- **Study notes:** Confirm in harness whether this file is deleted/renamed at runtime to create the negative condition; the directory name alone does not prove runtime state.

