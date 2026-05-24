# Research: sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config/etc/login.defs

Source group: `group-004591-c0f5ecab2e21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config/etc/group`
- **Purpose:** Group database fixture for a `shadow` test environment; provides canonical GID/name mappings used by account tools.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; password field is `x` (delegated to `gshadow`).
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Enables `chage` test setup to run in a realistic NSS-style local-files context, even if `chage` mostly focuses on passwd/shadow aging data.
- **Risks/edge cases:** If group names diverge from `gshadow`, some tools emit warnings/fail lookups; high-ID test user/group (`foo`) checks non-system account paths.
- **Study notes:** Verify one-to-one group name coverage with `gshadow` and check `foo` consistency across all account files.

### FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Secure group database companion to `/etc/group` for the same test fixture.
- **Important symbols/config:** Mostly `*` locked group passwords; `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Name-level parity expected with `/etc/group`; consumed by shadow-utils group management code paths.
- **Integration role:** Completes realistic auth/account file set for tests that may initialize full shadow state, even if not directly asserting group-password behavior.
- **Risks/edge cases:** Password token variation (`*` vs `x`) can exercise parser differences; missing/extra entries relative to `/etc/group` can trigger integrity checks.
- **Study notes:** Confirm that all groups in `/etc/group` exist here and that no membership/admin lists are needed for this scenario.

### FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config/etc/login.defs`
- **Purpose:** Global defaults fixture for shadow utilities behavior (aging defaults, UID/GID ranges, login policy knobs).
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, `ENV_PATH/ENV_SUPATH`.
- **Dependencies:** Parsed by multiple shadow tools (`useradd`, `passwd`, `chage`-adjacent flows); interacts with PAM assumptions noted in comments.
- **Integration role:** Stabilizes default-policy inputs so test outcomes aren’t environment-dependent.
- **Risks/edge cases:** Many options are PAM-obsoleted; relying on them in tests can hide distro-specific behavior differences. Defaults may mask explicit per-user shadow field issues.
- **Study notes:** For this test family, focus on whether `chage` reads direct shadow fields versus `login.defs` defaults when entries are missing/incomplete.

### FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config/etc/passwd`
- **Purpose:** Primary account list fixture containing users, UIDs/GIDs, homes, shells.
- **Important symbols/config:** `foo:abc:1000:1000::/nonexistent:/bin/sh`; many system users; password field present though shadow is also used.
- **Dependencies:** Must map usernames to `/etc/shadow` for aging/password state and to `/etc/group` for GID resolution.
- **Integration role:** Source of account existence for `chage`; this file can include users lacking shadow entries to trigger negative-path behavior.
- **Risks/edge cases:** `foo` has inline passwd token (`abc`) while also present in shadow (`!`), intentionally stressing precedence/locking semantics. Missing shadow counterparts for some passwd users is likely central to this test directory’s intent.
- **Study notes:** Cross-check which passwd users are absent in shadow (notably `bin`) since that likely drives the “no_shadow_entry” condition.

### FILE: `sources/base-system/shadow/tests/chage/15_chage-I_no_shadow_entry/config/etc/shadow`
- **Purpose:** Secure password/aging data fixture used directly by `chage`.
- **Important symbols/config:** 9-field shadow records with last-change/min/max/warn values; `foo:!` and `Debian-exim:!` locked; `root` has real hash; **`bin` entry is absent** though present in passwd.
- **Dependencies:** Username alignment with `/etc/passwd` is critical; `chage` operations depend on finding target records here.
- **Integration role:** Core file for validating behavior when requested account lacks a shadow record (the test case implied by directory name).
- **Risks/edge cases:** Deliberate passwd/shadow mismatch can produce hard failures or specific error messages; real-looking root hash is test data but should not leak into non-test environments.
- **Study notes:** The key condition to trace is passwd user present + shadow user missing; confirm test assertions around `chage -I` exit code/message and non-modification of unrelated entries.

