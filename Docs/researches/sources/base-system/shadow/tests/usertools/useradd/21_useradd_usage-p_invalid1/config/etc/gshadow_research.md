# Research: sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/gshadow

Source group: `group-007778-57ac05087aa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/group`
- Purpose: Static `/etc/group` fixture for a `useradd` test case (`usage-p_invalid1`), providing a known group database state before command execution.
- Important symbols/configuration: Standard Debian-like system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`), plus service groups (`crontab:101`, `Debian-exim:102`).
- Dependencies: Must stay consistent with `gshadow` group names and ordering assumptions used by test tooling; may also be referenced indirectly by `passwd` primary GIDs.
- Integration role: Acts as the baseline NSS local group source that `useradd` reads/updates when validating options or deciding whether to modify account files.
- Risks: Any mismatch with `gshadow` or changed GIDs can cause false failures unrelated to the `-p` behavior under test.
- Study notes: No member lists are populated; this isolates tests from supplementary-group side effects.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/gshadow`
- Purpose: Companion secure group database fixture for the same test scenario.
- Important symbols/configuration: Mostly locked group passwords (`*`), with explicit `x` placeholders for `crontab` and `Debian-exim`; empty admin/member fields throughout.
- Dependencies: Name-level one-to-one correspondence with `/etc/group` is critical for shadow-utils consistency checks.
- Integration role: Ensures `useradd` runs in an environment where both group databases exist and are parseable, even if the test primarily targets option handling.
- Risks: Divergence from `/etc/group` entries can trigger parsing/sync errors and mask intended `useradd -p` validation behavior.
- Study notes: Presence of both files indicates tests likely exercise real shadow-utils code paths rather than mocked account backends.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/passwd`
- Purpose: Baseline `/etc/passwd` fixture defining existing users before `useradd` is invoked.
- Important symbols/configuration: Canonical system accounts (`root`, `daemon`, `www-data`, `nobody`) and `Debian-exim`; fixed UID/GID map (notably `nobody:65534:65534`); shells mostly `/bin/sh`, service account with `/bin/false`.
- Dependencies: Usernames must align with `/etc/shadow`; primary GIDs should exist in `/etc/group`.
- Integration role: Provides deterministic account namespace for checking whether invalid `useradd` usage leaves user DB unchanged.
- Risks: Legacy distro-specific defaults (UID/GID layout, home paths, shells) may differ from other environments, so portability of expected outputs can be limited.
- Study notes: No regular human user exists in fixture, reducing collision noise for add-user tests.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/shadow`
- Purpose: Secure password-aging fixture paired with `/etc/passwd` for the test environment.
- Important symbols/configuration: `root` has an actual hash; most system accounts are locked with `*`; `Debian-exim` locked with `!`; consistent aging fields (`0:99999:7` pattern).
- Dependencies: Strict username parity with `/etc/passwd` is required; shadow field formatting must be valid for shadow-utils parsers.
- Integration role: Lets tests verify `useradd` option error paths in a realistic shadow-enabled setup, including handling of password-related options like `-p`.
- Risks: Realistic hash-looking values can be mistaken as security-sensitive data (likely test-only, but still should not be reused); malformed aging fields would cause unrelated parser failures.
- Study notes: The mix of `*` and `!` lock markers is useful for understanding how test fixtures emulate heterogeneous system account states.

