# Research: sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config_chroot/etc/login.defs

Source group: `group-004712-a6b49e759744`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config_chroot/etc/group`
- **Purpose:** Seed `/etc/group` for a `grpconv --root` chroot test, with multiple password-field states to exercise conversion behavior.
- **Important symbols/config:**  
  - Group password field variants: hashed (`root:$1$...`), locked (`*`, `!`), plaintext-like (`users:foo`), and empty (`nogroup::65534`).  
  - High-ID custom principals: `myuser` group `424242`.
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and account names (`root`, `myuser`, system users).
- **Integration role:** Primary input to `grpconv`; expected to be transformed so sensitive group-password material is moved to shadow-group storage (typically `/etc/gshadow`) while `/etc/group` keeps placeholder semantics.
- **Risks:** Real password/hash material is present in a world-readable-style format typical of legacy group files; malformed/missing group mappings can affect conversion consistency.
- **Study notes:** This file is the core fixture for testing mixed legacy group-password cases in one run.

### `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config_chroot/etc/login.defs`
- **Purpose:** Provide baseline shadow-suite policy defaults inside chroot so account tools run with deterministic config.
- **Important symbols/config:**  
  - Identity ranges: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 1000`, `GID_MAX 60000`.  
  - Auth/session defaults: `PASS_MAX_DAYS`, `PASS_WARN_AGE`, `UMASK`, `LOGIN_RETRIES`, `LOGIN_TIMEOUT`.  
  - Logging toggles like `SYSLOG_SU_ENAB`, `FAILLOG_ENAB`.
- **Dependencies:** Consumed by shadow utilities broadly; only indirectly related to `grpconv`.
- **Integration role:** Environmental support fixture rather than direct test target; stabilizes behavior across chrooted tool invocations.
- **Risks:** Many options are PAM-obsoleted; relying on them for runtime auth semantics in modern stacks can be misleading.
- **Study notes:** In this test context, treat as scaffolding config, not the main conversion signal.

### `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config_chroot/etc/passwd`
- **Purpose:** Provide user/group identity map required by the chroot test environment.
- **Important symbols/config:**  
  - Standard system accounts plus `myuser` (`424242`) and `testsuite` (`424243`).  
  - Password field mostly `x` (shadowed), but `testsuite` has empty passwd field.
- **Dependencies:** Must stay coherent with `/etc/group` (GIDs) and `/etc/shadow` (for shadowed accounts).
- **Integration role:** Secondary fixture for account DB consistency while running `grpconv`; not the direct object of conversion.
- **Risks:** `testsuite` exists in passwd without corresponding shadow entry; can be an intentional edge case but may trigger warnings in some tools.
- **Study notes:** Presence of both normal and irregular entries helps ensure conversion tooling tolerates imperfect account DBs.

### `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config_chroot/etc/shadow`
- **Purpose:** Provide shadow password data for users in the chroot fixture.
- **Important symbols/config:**  
  - Hashes for `root` and `myuser`; many system accounts locked with `*`; `Debian-exim` locked with `!`.  
  - Aging fields populated (`lastchg:min:max:warn` pattern).
- **Dependencies:** Mirrors `/etc/passwd` user set, though not complete (`testsuite` missing).
- **Integration role:** Establishes realistic shadowed-user environment while `grpconv` operates on group-side data.
- **Risks:** Missing shadow row for an existing passwd user can represent a consistency defect (possibly deliberate for resilience testing).
- **Study notes:** Confirms test intentionally mixes “clean” and “inconsistent” account states to validate robustness of chrooted shadow tooling.

