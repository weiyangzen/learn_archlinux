# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/gshadow

Source group: `group-007571-2e7a777ce5b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/group`
- **Purpose:** Group database fixture for a `chpasswd` + PAM test scenario (`04_chpasswd_no_shadow_entry`).
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; mostly system groups with low GIDs, plus `users` (100), `crontab` (101), `Debian-exim` (102), and `nogroup` (65534).
- **Dependencies:** Consumed with matching `passwd`/`shadow`/`gshadow` fixture files; parsed by shadow utilities and libc/NSS group lookups.
- **Integration role:** Provides deterministic group/GID mapping while password updates are tested, avoiding host-system dependence.
- **Risks:** Cross-file drift risk (e.g., `nogroup` exists here but no visible `gshadow` entry in provided fixture); tests may become brittle if assumptions about strict group-shadow parity change.
- **Study notes:** Verify which account `chpasswd` targets and whether group membership is intentionally empty for all entries.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `group`.
- **Important symbols/config:** `/etc/gshadow` format `group:passwd:admins:members`; most entries use `*` (non-usable), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must align with `group` names for parser/tool behavior; used by shadow-group tooling.
- **Integration role:** Completes the account database set for isolated test execution under the test config root.
- **Risks:** Missing `nogroup` relative to `group` may be intentional edge data or accidental mismatch; either can affect behavior depending on strictness in readers.
- **Study notes:** Check test harness/setup scripts for whether this mismatch is asserted, ignored, or normalized.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/passwd`
- **Purpose:** User account fixture defining login identities and UID/GID mappings.
- **Important symbols/config:** `/etc/passwd` format `user:x:uid:gid:gecos:home:shell`; includes system users plus `nobody` (65534) and `Debian-exim` (102, `/bin/false` shell).
- **Dependencies:** UID/GID linkage to `group`; password placeholder `x` implies real password state in `shadow`.
- **Integration role:** Source-of-truth for account existence when `chpasswd` processes input; critical in a “no shadow entry” scenario because passwd/shadow consistency is the tested boundary.
- **Risks:** If a test mutates `passwd` without synchronized `shadow`, behavior depends on PAM/modules and may vary across build/runtime configs.
- **Study notes:** Identify whether the scenario creates a passwd-only user at runtime or starts from a prepared mismatch in another test step.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `passwd`.
- **Important symbols/config:** `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most service users use `*`, `Debian-exim` uses `!` (locked).
- **Dependencies:** Must map usernames from `passwd`; interpreted by `chpasswd`, PAM stack, and shadow library code paths.
- **Integration role:** Defines baseline credential/aging state before `chpasswd` mutation attempts in this test case.
- **Risks:** Legacy MD5 hash is weak (acceptable in fixture but unsafe outside tests); any intended missing-entry behavior is not visible directly here and likely created during execution, so tracing setup steps is necessary.
- **Study notes:** Review the test driver for when/where a shadow entry is removed or omitted and what exit code/message is asserted.

